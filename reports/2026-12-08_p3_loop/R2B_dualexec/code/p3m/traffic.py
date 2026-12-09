"""Packet sources and cutover mechanisms. Times are integer simulation slots."""

from collections import defaultdict
from dataclasses import dataclass, replace
from math import ceil, floor
from random import Random


@dataclass(frozen=True)
class Packet:
    id: int
    logical: int
    ue: int
    size: int
    release: int
    arrival: int
    deadline: int | None
    kind: str
    frame: int | None = None
    gnb_deadline: int | None = None
    ingress: int | None = None

    def __post_init__(self):
        if self.size <= 0 or self.release > self.arrival:
            raise ValueError("Invalid packet size or release/arrival order")


def scheduler_deadline(packet):
    """M10 uses a single clock unless a separate scheduler deadline is supplied."""
    return packet.deadline if packet.gnb_deadline is None else packet.gnb_deadline


def batches(rate, first, end, phase=0.0):
    """Cumulative rounding preserves the mean rate without Poisson arrivals."""
    return [floor((t + 1) * rate + phase) - floor(t * rate + phase)
            for t in range(end - first)]


def cbr(t0, t1, sizes, rate, phase=0.0):
    for t, count in enumerate(batches(rate, t0, t1, phase), t0):
        yield from ((t, sizes) for _ in range(count))


def truncated_normal(rng, mean, sd, lower, upper):
    if lower == upper or sd == 0:
        return min(upper, max(lower, mean))
    value = rng.gauss(mean, sd)
    while not lower <= value <= upper:
        value = rng.gauss(mean, sd)
    return value


def xr_frame_batches(traffic, end, slot_ms, rng):
    period = 1000 / traffic.fps / slot_ms
    phase = rng.random() * period
    frame = 0
    while (nominal := int(frame * period + phase) + traffic.first) < end:
        if traffic.frame_jitter_sd:
            jitter = round(truncated_normal(rng, 0, traffic.frame_jitter_sd,
                                            -traffic.frame_jitter, traffic.frame_jitter))
        else:
            jitter = rng.randint(-traffic.frame_jitter, traffic.frame_jitter)
        release = min(end - 1, max(traffic.first, nominal + jitter))
        low, high = (x * traffic.frame_mean for x in traffic.frame_size_bounds)
        size = max(1, round(truncated_normal(rng, traffic.frame_mean, traffic.frame_sd, low, high)))
        full, tail = divmod(size, traffic.packet_max)
        sizes = (traffic.packet_max,) * full
        yield release, sizes + ((tail,) if tail else ())
        frame += 1


def ftp(traffic, slot_ms, rng):
    t = traffic.first
    while t < traffic.competitor_stop:
        full, tail = divmod(traffic.ftp_file_bytes, traffic.packet_max)
        yield from ((t, traffic.packet_max) for _ in range(full))
        if tail:
            yield t, tail
        t += max(1, ceil(rng.expovariate(slot_ms / traffic.ftp_mean_idle_ms)))


def protected_source(traffic, slot_ms, rng):
    if traffic.mode == "xr":
        batches = sorted(xr_frame_batches(traffic, traffic.offered_stop, slot_ms, rng))
        intra = next((i for i, (t, _) in enumerate(batches) if t >= traffic.cutover), None)
        rows = []
        for frame, (t, sizes) in enumerate(batches):
            if traffic.generator == "G5" and frame == intra:
                full, tail = divmod(round(sum(sizes) * traffic.intra_ratio), traffic.packet_max)
                sizes = (traffic.packet_max,) * full + ((tail,) if tail else ())
            rows.extend((t, size, frame) for size in sizes)
        return rows
    if traffic.mode != "old":
        raise ValueError(f"Unknown traffic mode: {traffic.mode}")
    burst_at = traffic.offered_start + traffic.burst_offset + rng.randint(0, traffic.burst_jitter)
    rows = list(cbr(traffic.first, traffic.offered_start, traffic.bytes, traffic.base_before))
    rows.extend(cbr(traffic.offered_start, traffic.offered_stop, traffic.bytes,
                    traffic.protected_rate, rng.random()))
    for t in range(burst_at, min(traffic.offered_stop, burst_at + traffic.burst_width)):
        rows.extend([(t, traffic.bytes)] * traffic.burst_extra)
    if traffic.generator == "G0":
        at, count = traffic.prefill
        rows.extend([(at, traffic.bytes)] * count)
    return [(t, size, t) for t, size in sorted(rows, key=lambda item: item[0])]


def protected_deliveries(traffic, source, slot_ms):
    """Yield logical ID, generation slot, queue arrival slot, size and class."""
    for logical, t, arrival, size, kind, _, _ in _protected_paths(traffic, source, slot_ms):
        yield logical, t, arrival, size, kind


def _protected_paths(traffic, source, slot_ms, hold_budget=None):
    """Also expose egress and pre-hold ingress for the mixed-clock model."""
    mode = traffic.generator
    cut = traffic.cutover
    old_delay, new_delay = traffic.path_a, traffic.path_b
    migration = traffic.migration
    if migration is not None:
        cut = migration.commit
    downtime = traffic.downtime if migration is None else migration.downtime
    if mode not in ("none", "G0", "G1", "G2", "G3", "G4", "G5", "G6") or (mode == "G0" and traffic.mode != "old"):
        raise ValueError("G0 is old-paper only; supported generators are none and G0–G6")
    if min(old_delay, new_delay, traffic.overlap, traffic.downtime,
           traffic.old_queue, traffic.pace_delay) < 0 or traffic.old_rate < 1:
        raise ValueError("Invalid cutover delay, queue or pacing parameters")
    if traffic.pace is not None and traffic.pace < 1:
        raise ValueError("Pacing cap must be positive")

    old_indices = [i for i, (t, _, _) in enumerate(source) if t < cut]
    held = set()
    held_frames = {}
    if mode == "G4":
        if traffic.old_frame_fps is not None:
            frames = list(dict.fromkeys(frame for t, _, frame in source if cut - traffic.hold_slots <= t < cut))
            if traffic.old_frame_cap:
                for i, frame in enumerate(frames[-traffic.old_frame_cap:]):
                    held_frames[frame] = cut + ceil(i * 1000 / (slot_ms * traffic.old_frame_fps))
        elif traffic.old_queue:
            held.update(old_indices[-traffic.old_queue:])
    held_count = 0
    new_start = cut + (downtime if mode == "G3" else 0)
    pacing = {"old": (-1, 0), "new": (new_start + traffic.pace_delay, 0)}

    def paced_departure(replica, departure):
        next_slot, used = pacing[replica]
        if departure > next_slot:
            next_slot, used = departure, 0
        elif traffic.pace is not None and used == traffic.pace:
            next_slot, used = next_slot + 1, 0
        pacing[replica] = next_slot, used + 1
        return next_slot
    catchups = {}
    flush = cut
    if mode == "G6":
        first_new = min((t + new_delay for t, _, _ in source if t >= cut), default=cut + new_delay)
        old_drained = max((source[i][0] + old_delay + 1 for i in old_indices), default=cut)
        flush = max(first_new + traffic.hold_flush, old_drained)
    for logical, (t, size, frame) in enumerate(source):
        if t < cut:
            departure = held_frames.get(frame, t)
            if logical in held:
                departure = cut + held_count // traffic.old_rate
                held_count += 1
            if traffic.pace_always:
                departure = paced_departure("old", departure)
            penalty = migration.penalty if migration and departure >= migration.trigger else 0
            ingress = departure + old_delay + penalty
            yield logical, t, ingress, size, "inherited", departure, ingress
            continue
        if mode == "none":
            departure = paced_departure("old", t) if traffic.pace_always else t
            yield logical, t, departure + old_delay, size, "new", departure, departure + old_delay
            continue
        if mode == "G2" and traffic.copies > 1 and t < cut + traffic.overlap and not traffic.suppress_duplicates:
            departure = paced_departure("old", t) if traffic.pace_always else t
            yield logical, t, departure + old_delay, size, "new", departure, departure + old_delay
        departure = t
        if migration and t < cut + migration.fallback:
            old_path = old_delay + migration.penalty
            latest = t + traffic.deadline - migration.minimum_air
            if t + old_path <= latest < cut + migration.predicted_downtime + new_delay:
                yield logical, t, t + old_path, size, "new", t, t + old_path
                continue
        if mode == "G3" and t < new_start:
            earliest = new_start
            if traffic.catchup_fps is not None and frame not in catchups:
                ready = earliest + ceil(len(catchups) * 1000 / (slot_ms * traffic.catchup_fps))
                if ready < t + traffic.deadline:
                    catchups[frame] = ready
            departure = catchups.get(frame, earliest if traffic.catchup_fps is None else t + traffic.deadline)
            if departure >= t + traffic.deadline:
                # Keep expired frames in the offered denominator without injecting them at RLC.
                yield logical, t, None, size, "new", departure, None
                continue
        if mode == "G3" and catchups:
            departure = max(departure, max(catchups.values())) if t >= cut + traffic.downtime else departure
        if traffic.pace is not None or traffic.pace_delay:
            departure = paced_departure("new", departure)
        path = min(old_delay, new_delay) if (mode == "G2" and traffic.copies > 1
                and t < cut + traffic.overlap and traffic.suppress_duplicates) else new_delay
        ingress = arrival = departure + path
        if mode == "G6":
            arrival = max(arrival, flush)
            if hold_budget is not None:
                # First slot with strictly fewer than hold_budget usable slots left.
                urgent = max(ingress, t + traffic.deadline - hold_budget + 1)
                arrival = min(arrival, urgent)
        if traffic.stale_edge and arrival >= t + traffic.deadline:
            arrival = None
        yield logical, t, arrival, size, "new", departure, ingress


def _bridge_paths(scenario, source):
    traffic, bridge = scenario.traffic, scenario.bridge
    raw = _protected_paths(replace(traffic, stale_edge=False), source, scenario.radio.slot_ms,
                           bridge.hold_budget)
    paths = list(raw)
    egress = {}
    for logical, _, _, _, _, departed, _ in paths:
        frame = source[logical][2]
        egress[frame] = min(departed, egress.get(frame, departed))
    out = []
    for logical, release, arrival, size, kind, _, _ in paths:
        start = egress[source[logical][2]]
        remaining = release + traffic.deadline - start
        if start >= traffic.cutover and (
                (traffic.stale_edge and remaining <= 0)
                or (bridge.min_budget is not None and remaining < bridge.min_budget)):
            arrival = None
        out.append((logical, release, arrival, size, kind))
    return out


def _gnb_deadline(scenario, p, ingress, budget):
    bridge = scenario.bridge
    if p.deadline is None or (bridge.tag and (not p.ue or bridge.tag_rivals)):
        return p.deadline
    cn = bridge.rival_cn if p.ue and bridge.rival_cn is not None else bridge.cn
    cut = scenario.traffic.cutover
    extra = (bridge.extra_offset if scenario.traffic.generator != "none"
             and cut <= ingress < cut + bridge.window else 0)
    return ingress + budget - cn - extra - 1


def generate(scenario, seed, frame_deadlines=None):
    traffic, radio = scenario.traffic, scenario.radio
    source = protected_source(traffic, radio.slot_ms, Random(seed))
    packets = []
    omitted = set()
    deliveries = (list(protected_deliveries(traffic, source, radio.slot_ms))
                  if scenario.bridge is None else _bridge_paths(scenario, source))
    anchor_traffic = replace(traffic, pace=None, pace_always=False, pace_delay=0,
                             suppress_duplicates=False, stale_edge=False)
    first_ingress = {}
    if scenario.deadline_clock == "arrival" or scenario.bridge is not None:
        reference = (deliveries if scenario.bridge is not None or traffic == anchor_traffic else
                     protected_deliveries(anchor_traffic, source, radio.slot_ms))
        for logical, _, arrival, _, _ in reference:
            if arrival is not None:
                unit = source[logical][2] if traffic.mode == "xr" else logical
                first_ingress[unit] = min(arrival, first_ingress.get(unit, arrival))
    for logical, t, arrival, size, kind in deliveries:
        release = t + (traffic.mode == "old")
        frame = source[logical][2] if traffic.mode == "xr" else None
        if arrival is None:
            omitted.add(len(packets))
            arrival = release + traffic.path_b
        anchor = release
        if scenario.deadline_clock == "arrival":
            # An omitted frame has no ingress. Keep it in the denominator using its
            # nominal path anchor in this branch.
            unit = frame if frame is not None else logical
            anchor = max(release, first_ingress.get(unit, release + traffic.path_b))
        deadline = anchor + traffic.deadline - 1
        if frame_deadlines is not None and frame is not None:
            deadline = frame_deadlines[0, frame]
        p = Packet(len(packets), logical, 0, size, release, max(release, arrival), deadline, kind, frame)
        if scenario.bridge is not None:
            ingress = first_ingress.get(frame)
            if ingress is not None:
                p = replace(p, ingress=ingress, gnb_deadline=_gnb_deadline(scenario, p, ingress, traffic.deadline))
        packets.append(p)
    logical = len(source)
    competitor_delay = traffic.path_a if traffic.competitor_path is None else traffic.competitor_path
    for ue in range(1, traffic.competitors + 1):
        rng = Random(seed + 5303 * ue)
        profile = traffic.competitor_profile
        if profile in ("stable", "cbr"):
            base = cbr(traffic.first, traffic.competitor_stop, traffic.bytes,
                       traffic.competitor_rate, rng.random())
        elif profile == "burst":
            level, peak, offset, width, jitter = traffic.competitor_burst
            start = traffic.offered_start + offset + rng.randint(0, jitter)
            base = ((t, traffic.bytes) for t in range(traffic.first, traffic.competitor_stop)
                    for _ in range(peak if start <= t < start + width else level))
        elif profile == "xr":
            rival = replace(traffic, frame_mean=traffic.rival_frame_mean or traffic.frame_mean,
                            frame_sd=traffic.rival_frame_sd if traffic.rival_frame_sd is not None else traffic.frame_sd)
            xr = [(t, size, frame, False)
                  for frame, (t, sizes) in enumerate(xr_frame_batches(rival, traffic.competitor_stop, radio.slot_ms, rng))
                  for size in sizes]
            extra = ((t, size, None, traffic.extra_is_be) for t, size in
                     cbr(traffic.first, traffic.competitor_stop, traffic.bytes,
                         traffic.extra_competitor_packets_per_slot, rng.random()))
        elif profile == "ftp":
            base = ftp(traffic, radio.slot_ms, rng)
        elif profile == "full-buffer":
            capacity = radio.capacities(radio.max_mcs, 14)[radio.prbs]
            base = ((traffic.first, (scenario.stop + 1) * capacity),)
        else:
            raise ValueError(f"Unknown competitor profile: {profile}")
        workload = (sorted([*xr, *extra], key=lambda row: row[0]) if profile == "xr" else
                    ((t, size, None, profile == "full-buffer") for t, size in base))
        for t, size, frame, be in workload:
            release = t + (traffic.mode == "old")
            arrival = max(release, t + competitor_delay)
            anchor = release if scenario.deadline_clock == "release" else arrival
            budget = traffic.rival_deadline or traffic.deadline
            deadline = None if be else anchor + budget - 1
            if frame_deadlines is not None and frame is not None:
                deadline = frame_deadlines[ue, frame]
            p = Packet(len(packets), logical, ue, size, release, arrival, deadline,
                       "background" if be else "competitor", frame)
            if scenario.bridge is not None:
                p = replace(p, ingress=arrival, gnb_deadline=_gnb_deadline(scenario, p, arrival, budget))
            packets.append(p)
            logical += 1
    return tuple(packets), frozenset(omitted)


def index_arrivals(packets, omitted=()):
    arrivals = defaultdict(list)
    for p in packets:
        if p.id not in omitted:
            arrivals[p.arrival].append(p)
    return {t: tuple(sorted(batch, key=lambda p: p.id)) for t, batch in arrivals.items()}


def pending_packet(packet, remaining, t0):
    if remaining == packet.size and t0 <= packet.arrival:
        return packet
    return replace(packet, size=remaining, arrival=max(t0, packet.arrival))


def score_unit(packet, frames):
    if frames and packet.frame is not None:
        return packet.ue, packet.frame
    return -1, packet.logical


def score_units(packets, ids, frames):
    """Index a scored PDU set by its required logical packets and physical copies."""
    units = {}
    for packet in packets:
        if packet.logical in ids:
            members = units.setdefault(score_unit(packet, frames), {})
            members.setdefault(packet.logical, []).append(packet)
    return units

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

    def __post_init__(self):
        if self.size <= 0 or self.release > self.arrival:
            raise ValueError("Invalid packet size or release/arrival order")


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
        return [(t, size, frame) for frame, (t, sizes) in enumerate(batches) for size in sizes]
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
    mode = traffic.generator
    cut = traffic.cutover
    old_delay, new_delay = traffic.path_a, traffic.path_b
    if mode not in ("G0", "G1", "G2", "G3", "G4") or (mode == "G0" and traffic.mode != "old"):
        raise ValueError("G0 is old-paper only; supported generators are G0–G4")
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
    next_pace = cut + traffic.downtime if mode == "G3" else cut
    next_pace += traffic.pace_delay
    used_at_pace = 0
    catchups = {}
    for logical, (t, size, frame) in enumerate(source):
        if t < cut:
            departure = held_frames.get(frame, t)
            if logical in held:
                departure = cut + held_count // traffic.old_rate
                held_count += 1
            yield logical, t, departure + old_delay, size, "inherited"
            continue
        if mode == "G2" and t < cut + traffic.overlap:
            yield logical, t, t + old_delay, size, "new"
        departure = t
        if mode == "G3" and t < cut + traffic.downtime:
            earliest = cut + traffic.downtime
            if traffic.catchup_fps is not None and frame not in catchups:
                ready = earliest + ceil(len(catchups) * 1000 / (slot_ms * traffic.catchup_fps))
                if ready < t + traffic.deadline:
                    catchups[frame] = ready
            departure = catchups.get(frame, earliest if traffic.catchup_fps is None else t + traffic.deadline)
            if departure >= t + traffic.deadline:
                # Keep expired frames in the offered denominator without injecting them at RLC.
                yield logical, t, None, size, "new"
                continue
        if mode == "G3" and catchups:
            departure = max(departure, max(catchups.values())) if t >= cut + traffic.downtime else departure
        if traffic.pace is not None or traffic.pace_delay:
            if departure > next_pace:
                next_pace = departure
                used_at_pace = 0
            elif traffic.pace is not None and used_at_pace == traffic.pace:
                next_pace += 1
                used_at_pace = 0
            departure = next_pace
            used_at_pace += 1
        yield logical, t, departure + new_delay, size, "new"


def generate(scenario, seed):
    traffic, radio = scenario.traffic, scenario.radio
    source = protected_source(traffic, radio.slot_ms, Random(seed))
    packets = []
    omitted = set()
    for logical, t, arrival, size, kind in protected_deliveries(traffic, source, radio.slot_ms):
        # Old UDP emits within the named millisecond and is timestamped at the next
        # integer boundary in the slot model. Its cohort uses the original source time.
        release = t + (traffic.mode == "old")
        if arrival is None:
            omitted.add(len(packets))
            arrival = release + traffic.path_b
        packets.append(Packet(len(packets), logical, 0, size, release, max(release, arrival),
                              release + traffic.deadline - 1, kind))
    logical = len(source)
    competitor_delay = traffic.path_a if traffic.competitor_path is None else traffic.competitor_path
    for ue in range(1, traffic.competitors + 1):
        rng = Random(seed + 5303 * ue)
        profile = traffic.competitor_profile
        if profile in ("stable", "cbr"):
            workload = cbr(traffic.first, traffic.competitor_stop, traffic.bytes,
                           traffic.competitor_rate, rng.random())
        elif profile == "burst":
            base, peak, offset, width, jitter = traffic.competitor_burst
            start = traffic.offered_start + offset + rng.randint(0, jitter)
            workload = ((t, traffic.bytes) for t in range(traffic.first, traffic.competitor_stop)
                        for _ in range(peak if start <= t < start + width else base))
        elif profile == "xr":
            rival = replace(traffic, frame_mean=traffic.rival_frame_mean or traffic.frame_mean,
                            frame_sd=traffic.rival_frame_sd if traffic.rival_frame_sd is not None else traffic.frame_sd)
            xr = [(t, size) for t, sizes in xr_frame_batches(rival, traffic.competitor_stop, radio.slot_ms, rng)
                  for size in sizes]
            extra = cbr(traffic.first, traffic.competitor_stop, traffic.bytes,
                        traffic.extra_competitor_packets_per_slot, rng.random())
            workload = sorted([*xr, *extra], key=lambda row: row[0])
        elif profile == "ftp":
            workload = ftp(traffic, radio.slot_ms, rng)
        elif profile == "full-buffer":
            capacity = radio.capacities(radio.max_mcs, 14)[radio.prbs]
            # One BE packet always available, with no deadline and no score weight.
            workload = ((traffic.first, (scenario.stop + 1) * capacity),)
        else:
            raise ValueError(f"Unknown competitor profile: {profile}")
        for t, size in workload:
            release = t + (traffic.mode == "old")
            be = profile == "full-buffer"
            packets.append(Packet(len(packets), logical, ue, size, release,
                                  max(release, t + competitor_delay),
                                  None if be else release + traffic.deadline - 1,
                                  "background" if be else "competitor"))
            logical += 1
    return tuple(packets), frozenset(omitted)


def index_arrivals(packets, omitted=()):
    arrivals = defaultdict(list)
    for p in packets:
        if p.id not in omitted:
            arrivals[p.arrival].append(p)
    return {t: tuple(sorted(batch, key=lambda p: p.id)) for t, batch in arrivals.items()}


def pending_packet(packet, remaining, t0):
    return replace(packet, size=remaining, arrival=max(t0, packet.arrival))

"""Causal frame encoding/feedback around an M10 NR episode."""
from collections import defaultdict
from dataclasses import dataclass, replace
from functools import cached_property
from math import ceil
from random import Random
from statistics import mean

from .policies import Policy, Spec
from .sim import Episode, FIFO
from .traffic import Packet, generate, index_arrivals, protected_deliveries, xr_frame_batches

STRIPS = 24
PERIODIC_REFRESH = 8
LONGEST_REFRESH = 12
BASE_BREAK_MS = 7
REFERENCE_BYTES = 1920 * 1080 * 3 // 2
# R1A fit: (2.3 MB - 0.0943 MB) / (82.4 ms - 6.8 ms).
RESIDUAL_COPY_BYTES_PER_MS = (2_300_000 - 94_300) / (82.4 - 6.8)
STATE_BYTES = 2_300_000
ESTIMATOR_MS = 20
TELEMETRY_LAG_MS = 2
FOOTER_FRAMES = 256


@dataclass(frozen=True)
class Arm:
    name: str
    period: int = 0
    eta: float = 0.0
    delta_ms: int = 0
    limit: int = 0
    estimate: str = ""
    psi: str = "off"

    @property
    def family(self):
        return self.name.split("+", 1)[0].split("-", 1)[0]


@dataclass(frozen=True)
class Frame:
    number: int
    release: int
    deadline: int
    ids: tuple
    size: int
    strips: int
    reference: bool
    reset: bool
    intra: bool


@dataclass(frozen=True)
class Link:
    arrival: int | None
    encode: int | None


@dataclass
class Receiver:
    clean: int = STRIPS

    def settle(self, frame, met):
        if frame.reset:
            self.clean = 0
        if frame.reference:
            self.clean = min(STRIPS, self.clean + frame.strips) if met else 0
        return met and self.clean == STRIPS


def slots(ms, scenario):
    return ceil(ms / scenario.radio.slot_ms - 1e-9)


@dataclass
class RateBudget:
    target: int
    balance: int = 0

    def charge(self, size):
        self.balance += self.target - size
        return size

    def ordinary(self, nominal, reserve):
        # Pay an outstanding burst over later P pictures. Reinvest accumulated
        # credit gradually. The session footer reconciles the exact residual.
        if self.balance < 0:
            return max(self.target * 3 // 4, nominal + self.balance)
        return nominal + min(self.target - nominal, max(0, self.balance - reserve))

    def footer(self):
        # Fixed-duration accounting continuation, beyond all scored deadlines.
        total = FOOTER_FRAMES * self.target + self.balance
        assert total >= FOOTER_FRAMES, (self.target, self.balance)
        return FOOTER_FRAMES, total


def break_slots(scenario, arm, reference_bytes=REFERENCE_BYTES):
    if arm.family in ("CTL", "OFF"):
        return 0
    transfer = reference_bytes / RESIDUAL_COPY_BYTES_PER_MS if arm.family == "B3" else 0
    return slots(BASE_BREAK_MS + transfer, scenario)


def change_span(scenario):
    """Latest planned finish, including a complete cold refresh sweep."""
    traffic = scenario.traffic
    period = 1000 / traffic.fps
    cadence_guard = LONGEST_REFRESH * period + 2 * traffic.frame_jitter * scenario.radio.slot_ms
    refresh = slots(BASE_BREAK_MS + cadence_guard, scenario) + traffic.deadline
    b3 = (break_slots(scenario, Arm("B3")) + slots(period, scenario)
          + 2 * traffic.frame_jitter + traffic.deadline)
    return max(refresh, b3)


def link_map(scenario, releases, downtime):
    traffic = replace(scenario.traffic, generator="G3" if downtime else "none", downtime=downtime)
    source = [(t, 1, i) for i, t in enumerate(releases)]
    output = {}
    for number, _, arrival, _, kind in protected_deliveries(traffic, source, scenario.radio.slot_ms):
        path = traffic.path_a if not downtime or kind == "inherited" else traffic.path_b
        encode = None if arrival is None else arrival - path
        if encode is not None and encode >= releases[number] + traffic.deadline:
            encode = arrival = None
        output[number] = Link(arrival, encode)
    return output


class CodecFIFO(FIFO):
    def pending(self, t=None, limit=None):
        # All adjacent best-effort PDUs give EDF the same priority. Coalesce
        # them only in its queue view; the actual FIFO retains each PDU.
        assert t is None and limit is None
        output = []
        background = None
        size = 0
        for packet, remaining in self.entries:
            if packet.deadline is None:
                if background is None:
                    background = packet
                size += remaining
                continue
            if background is not None:
                output.append(replace(background, size=size))
                background = None
                size = 0
            output.append(packet if remaining == packet.size else replace(packet, size=remaining))
        if background is not None:
            output.append(replace(background, size=size))
        return tuple(output)


class CodecPolicy(Policy):
    """Keep the M10 allocator and add discard only within the marked XR flow."""

    def __init__(self, spec, scenario, marking, psi):
        super().__init__(spec, scenario)
        self.marking = marking
        self.psi = psi

    def drops(self, view):
        baseline = super().drops(view)
        if self.psi == "off" or 0 in view.blocked or not view.capacities[0][-1]:
            return baseline
        jobs = tuple(self.jobs(view.pending[0]).values())
        if not jobs:
            return baseline
        baseline = set(baseline)
        jobs = tuple(job for job in jobs if job[0].id not in baseline)
        demand = sum(size / cap[-1] for size, cap in zip(view.queues, view.capacities)
                     if size and cap[-1])
        if not jobs or demand <= 1:
            return baseline
        high = next((job for job in jobs if self.marking.get(job[0].frame, False)), ())
        low_before_high = high and jobs[0] is not high
        if self.psi == "guard":
            if low_before_high:
                head = jobs[0]
                # Only discard the earlier low-importance set if there is
                # insufficient immediate solo service for head plus imminent
                # reference and the reference has reached its last slot.
                if (high[0].deadline == view.t and
                        sum(p.size for p in (*head, *high)) > view.capacities[0][-1]):
                    baseline.update(p.id for p in head)
        elif self.psi == "timer":
            age_limit = max(1, self.scenario.traffic.deadline // 2)
            for job in jobs:
                if not self.marking.get(job[0].frame, False) and view.t - job[0].arrival >= age_limit:
                    baseline.update(p.id for p in job)
        else:
            raise ValueError(self.psi)
        return baseline


@dataclass
class Context:
    scenario: object
    seed: int
    caps: tuple
    releases: tuple
    originals: tuple
    rivals: tuple
    episode: Episode
    max_break: int
    observation_span: int
    attainable: bool
    solo_before: float

    @cached_property
    def rival_units(self):
        units = defaultdict(list)
        be = []
        for packet in self.rivals:
            if packet.frame is None:
                be.append(packet)
            else:
                units[packet.ue, packet.frame].append(packet)
        return tuple(units.values()), tuple(be)

    @cached_property
    def solo(self):
        return tuple(row[0][-1] for row in self.caps)


def context(scenario, seed, trace, attainable, solo_before):
    traffic, radio = scenario.traffic, scenario.radio
    batches = sorted(xr_frame_batches(traffic, traffic.offered_stop, radio.slot_ms, Random(seed)))
    releases = tuple(t for t, _ in batches)
    originals = tuple(sizes for _, sizes in batches)
    rivals, omitted = generate(replace(scenario, traffic=replace(traffic, offered_stop=0)), seed)
    assert not omitted
    caps = tuple(tuple(radio.capacities(mcs, radio.symbols(t)) for mcs in row)
                 for t, row in enumerate(trace))
    ep = Episode.build(scenario, seed, packets=rivals, trace=trace)
    return Context(scenario, seed, caps, releases, originals, rivals, ep,
                   break_slots(scenario, Arm("B3")), change_span(scenario), attainable, solo_before)


class Encoder:
    """One-reference I/P model with independent refresh strips and causal PLI."""

    def __init__(self, ctx, arm, ratio, gop, rtt, control=False):
        self.ctx = ctx
        self.arm = arm
        self.control = control
        self.ratio = ratio
        self.gop = gop
        self.rtt = slots(rtt, ctx.scenario)
        self.traffic = traffic = ctx.scenario.traffic
        self.target = traffic.frame_mean
        self.nominal_p = round(self.target * (gop or 30) / ((gop or 30) + ratio - 1))
        self.intra_bytes = self.nominal_p * ratio
        self.strip_bytes = max(1, ceil((self.intra_bytes - self.nominal_p) / STRIPS))
        self.receiver = Receiver()
        self.budget = RateBudget(self.target)
        self.pli_at = None
        self.outstanding = None
        self.pli_count = 0
        self.pli_answers = 0
        self.idrs = 0
        self.refresh_frames = 0
        self.cap_misses = 0
        self.refresh_left = 0
        self.refresh_steps = 0
        self.takeover_started = False
        self.frames = {}
        self.outcomes = {}
        self.important = {}
        self.phase = Random(ctx.seed + 6551).randrange(gop or PERIODIC_REFRESH)
        self.quiet_until = 0

    def settle(self, frame, completed, now):
        met = bool(frame.ids) and all(completed.get(pid, now) <= frame.deadline for pid in frame.ids)
        usable = met if self.arm.family == "OFF" else self.receiver.settle(frame, met)
        self.outcomes[frame.number] = met, usable
        if self.arm.family == "OFF":
            return
        if self.outstanding == frame.number:
            self.outstanding = None
        if usable and frame.reference:
            self.pli_at = None
        elif not usable and self.pli_at is None and self.outstanding is None:
            self.pli_at = now + self.rtt
            self.pli_count += 1

    def cap(self, release, now, arrival, prior):
        ctx, arm, radio = self.ctx, self.arm, self.ctx.scenario.radio
        horizon = slots(arm.delta_ms, ctx.scenario)
        deadline = release + self.traffic.deadline
        if arm.estimate == "future":
            return int(arm.eta * sum(ctx.solo[arrival:deadline]))
        stop = max(0, now - slots(TELEMETRY_LAG_MS, ctx.scenario))
        start = max(0, stop - slots(ESTIMATOR_MS, ctx.scenario))
        past = [ctx.solo[t] for t in range(start, stop) if radio.symbols(t) > 0]
        selected = past or [0]
        if arm.estimate == "p25":
            predictor = sorted(selected)[(len(selected) - 1) // 4]
        elif arm.estimate == "granted":
            grants = [min(row[2][0], ctx.solo[row[0]]) / ctx.solo[row[0]]
                      for row in prior[start:stop] if ctx.solo[row[0]] and row[2][0]]
            predictor = mean(selected) * (mean(grants) if grants else 1.0)
        elif arm.estimate == "mean":
            predictor = mean(selected)
        else:
            raise ValueError(arm.estimate)
        start_usable = max(arrival, now + horizon)
        dl_slots = sum(radio.symbols(t) > 0 for t in range(start_usable, deadline))
        return int(arm.eta * predictor * dl_slots)

    def decide(self, number, release, now, arrival, prior):
        arm, family = self.arm, self.arm.family
        start_target = not self.control and family != "OFF" and release >= self.traffic.cutover
        start_target = start_target and not self.takeover_started
        self.takeover_started |= start_target
        reset = start_target and family != "B3"
        feedback = self.pli_at is not None and now >= self.pli_at
        base = self.budget.ordinary(self.nominal_p, self.intra_bytes - self.nominal_p)
        if family == "OFF":
            return sum(self.ctx.originals[number]), 0, True, False, False
        if family == "B1":
            if feedback:
                # The next fixed-size intra region is already a refresh.
                self.pli_at = None
                self.pli_answers += 1
            return self.target, STRIPS // arm.period, True, reset, False

        new_progressive = start_target and family in ("B2", "M1", "M2", "OR")
        if new_progressive:
            self.refresh_left = STRIPS
            self.refresh_steps = arm.period if family == "B2" else arm.limit
            self.pli_at = None
            self.quiet_until = now + self.traffic.deadline + self.rtt

        if self.refresh_steps:
            if family == "B2":
                count = ceil(self.refresh_left / self.refresh_steps)
            else:
                cap = self.cap(release, now, arrival, prior)
                count = min(self.refresh_left, max(0, (cap - base) // self.strip_bytes))
                self.cap_misses += int(count == 0)
            self.refresh_left -= count
            self.refresh_steps -= 1
            if self.refresh_left == 0:
                self.refresh_steps = 0
            if self.refresh_steps == 0:
                self.quiet_until = now + self.traffic.deadline
            if count:
                self.refresh_frames += 1
                return base + count * self.strip_bytes, count, True, reset, False
            return base, 0, True, reset, False

        scheduled_intra = (self.gop and (number + self.phase) % self.gop == 0
                           and not (start_target and family == "B3"))
        if (start_target and family == "B0") or scheduled_intra or (feedback and now >= self.quiet_until and not (start_target and family == "B3")):
            self.pli_at = None
            self.outstanding = number
            self.pli_answers += int(feedback)
            self.idrs += 1
            return self.intra_bytes, STRIPS, True, reset, True
        if self.gop == 0:
            self.refresh_frames += 1
            return base, STRIPS // PERIODIC_REFRESH, True, reset, False
        # Low-delay temporal pattern: odd ordinary pictures are disposable.
        return base, 0, number % 2 == 0, reset, False


def simulate(ctx, arm, ratio, gop, rtt, weight=1.0, *, control=False):
    """Couple each encoder to the same NR slot engine; feedback never looks ahead."""
    s, traffic = ctx.scenario, ctx.scenario.traffic
    delay = 0 if control else break_slots(s, arm)
    encoder = Encoder(ctx, arm, ratio, gop, rtt, control)
    links = link_map(s, ctx.releases, delay)
    encoding, settling = defaultdict(list), defaultdict(list)
    for number, release in enumerate(ctx.releases):
        deadline = release + traffic.deadline - 1
        link = links[number]
        if link.encode is None:
            settling[deadline + 1].append(Frame(number, release, deadline, (), traffic.frame_mean,
                                               0, False, False, False))
            encoder.frames[number] = settling[deadline + 1][-1]
        else:
            encoding[link.encode].append(number)
    arrivals = {t: list(items) for t, items in index_arrivals(ctx.rivals).items()}
    state = ctx.episode.initialize()
    state.queues = tuple(CodecFIFO() for _ in state.queues)
    spec = Spec("EDF-drop-530", "EDF-drop", drop_margin=530, weight=weight)
    policy = CodecPolicy(spec, s, encoder.important, arm.psi)
    groups = s.radio.groups(spec.partial)
    next_id = len(ctx.rivals)
    for t, caps in enumerate(ctx.caps):
        for frame in settling.pop(t, ()):
            encoder.settle(frame, state.result.completed, t)
        for number in encoding.get(t, ()):
            release = ctx.releases[number]
            deadline = release + traffic.deadline - 1
            arrival = links[number].arrival
            size, count, reference, reset, intra = encoder.decide(
                number, release, t, arrival, state.result.grants)
            encoder.budget.charge(size)
            packets = []
            full, tail = divmod(size, traffic.packet_max)
            chunks = ctx.originals[number] if arm.family == "OFF" else (
                (traffic.packet_max,) * full + ((tail,) if tail else ()))
            for amount in chunks:
                packets.append(Packet(next_id, next_id, 0, amount, release, arrival, deadline,
                                      "inherited" if release < traffic.cutover else "new", number))
                next_id += 1
            arrivals.setdefault(arrival, []).extend(packets)
            record = Frame(number, release, deadline, tuple(p.id for p in packets),
                           size, count, reference, reset, intra)
            encoder.frames[number] = record
            settling[deadline + 1].append(record)
            encoder.important[number] = reference
        for p in arrivals.pop(t, ()):
            if p.frame is not None and (p.ue, p.frame) in state.discarded_frames:
                state.result.dropped[p.id] = (t, "policy-frame")
            else:
                state.queues[p.ue].push(p)
        ctx.episode.slot(state, policy, t, caps, groups, None, ())
    assert encoder.frames.keys() == encoder.outcomes.keys()
    return encoder, state.result


def score(ctx, encoder, result, window):
    s, traffic = ctx.scenario, ctx.scenario.traffic
    lo = traffic.cutover - slots(50, s)
    hi = traffic.cutover + ctx.observation_span + slots(window, s)
    cohort = tuple(f for f in encoder.frames.values() if lo <= f.release <= hi)
    pre = tuple(f for f in cohort if f.release < traffic.cutover)
    rivals, background = ctx.rival_units
    rivals = tuple(unit for unit in rivals if lo <= unit[0].release <= hi)
    background = tuple(p for p in background if lo <= p.release <= hi)
    completed = result.completed
    be_until = hi + max(traffic.deadline, traffic.rival_deadline)
    n = len(encoder.frames)
    source_bytes = sum(f.size for f in encoder.frames.values())
    virtual_bytes = n * traffic.frame_mean - source_bytes
    # Expired-at-source releases still count toward the encoder's offered rate.
    # The post-episode continuation repays its complete signed byte imbalance.
    account = RateBudget(traffic.frame_mean, virtual_bytes)
    footer_frames, footer_bytes = account.footer()
    assert source_bytes + footer_bytes == (n + footer_frames) * traffic.frame_mean
    near = ctx.solo[traffic.cutover:traffic.cutover + slots(30, s)]
    avg = mean(near)
    variance = mean((x - avg) ** 2 for x in near)
    return dict(protected_n=len(cohort), pre_n=len(pre),
                pre_met=sum(encoder.outcomes[f.number][0] for f in pre),
                pre_usable=sum(encoder.outcomes[f.number][1] for f in pre),
                met=sum(encoder.outcomes[f.number][0] for f in cohort),
                usable=sum(encoder.outcomes[f.number][1] for f in cohort),
                rival_n=len(rivals),
                rival_met=sum(all(completed.get(p.id, s.stop) <= p.deadline for p in unit)
                              for unit in rivals),
                be_offered=sum(p.size for p in background),
                be_delivered=sum(p.size for p in background if completed.get(p.id, s.stop) <= be_until),
                protected_bytes=sum(f.size for f in cohort), session_bytes=source_bytes,
                footer_frames=footer_frames, footer_bytes=footer_bytes,
                rate_error_bytes=source_bytes + footer_bytes - (n + footer_frames) * traffic.frame_mean,
                state_bytes=0 if encoder.control else (STATE_BYTES + (REFERENCE_BYTES if encoder.arm.family == "B3" else 0)),
                break_ms=0 if encoder.control else break_slots(s, encoder.arm) * s.radio.slot_ms,
                encoded_bytes=sum(f.size for f in cohort if f.ids),
                source_expired=sum(not f.ids for f in cohort),
                pli=encoder.pli_count, pli_answers=encoder.pli_answers,
                idrs=encoder.idrs, refresh_frames=encoder.refresh_frames,
                cap_misses=encoder.cap_misses, capacity_variance=variance,
                slot_checks=result.capacity_checks)

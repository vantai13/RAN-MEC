"""Slot-level dual execution and epoch fencing for the XR cutover experiment."""

from bisect import bisect_left, bisect_right
from collections import defaultdict
from dataclasses import dataclass, replace
from random import Random
from statistics import median

from .config import realized_xr_load, xr_load
from .migration import MigrationPlan, StateMigration, decide, slots, timeline
from .policies import Spec
from .sim import Episode
from .traffic import protected_deliveries


REPLAY_SEED_OFFSET = 27191
REPLAY_LOW, REPLAY_HIGH = 0.25, 5.0
REPLAY_INPUT_MS = 1.0
RAN_DROP_MARGIN = 530
WEIGHTS = (0.5, 1, 2, 4, 8)
WINDOWS = (100, 200)


def replay_mean(warm_ms, fps, buffered):
    """Fluid catch-up with a warm worker and input arriving during catch-up."""
    interval = fps * REPLAY_INPUT_MS / 1000
    return (warm_ms + buffered * REPLAY_INPUT_MS) / (1 - interval)


def replay_multiplier(cv, seed):
    """Bounded beta with mean one and standard deviation cv before quantization."""
    if cv == 0:
        return 1.0
    width = REPLAY_HIGH - REPLAY_LOW
    mean = (1 - REPLAY_LOW) / width
    concentration = mean * (1 - mean) / (cv / width) ** 2 - 1
    return REPLAY_LOW + width * Random(seed + REPLAY_SEED_OFFSET).betavariate(
        mean * concentration, (1 - mean) * concentration)


@dataclass(frozen=True)
class Frame:
    release: int
    deadline: int
    size: int
    pdus: tuple


@dataclass(frozen=True)
class Plan:
    cut: int
    ready: int
    overlap: int
    hold: str = "none"
    hold_slots: int = 0
    copy_rule: str = "both"
    early_terminal: bool = False
    downtime: int = 0


@dataclass(frozen=True)
class Route:
    # Input rank is the canonical logical frame ID in the shared source.
    arrivals: tuple
    held: tuple = ()
    old: tuple = ()
    terminal: tuple = ()
    manifest_at: int = 0


def marker_floor(first_new, latest_old, delay):
    """Round-1 G6 ordering bound with an explicit latest old-path arrival."""
    return max(first_new + delay, latest_old + 1)


class DrainGate:
    """In-slot PSA release with delayed receiver completion and local expiry."""
    def __init__(self, holds, old, feedback, manifest_at=0):
        self.holds = holds
        self.old = old
        self.feedback = feedback
        self.manifest_at = manifest_at
        self.pending = []
        self.until = max(holds, default=-1)
        self.waiting = bool(holds)

    def __call__(self, t, arrivals, completed):
        if not self.waiting:
            return arrivals
        self.pending.extend(self.holds.get(t, ()))
        if not self.pending or t < self.manifest_at:
            return arrivals
        self.pending = [batch for batch in self.pending if batch[0].deadline >= t]
        for key, copies in tuple(self.old.items()):
            deadline, _ = key
            if t > deadline or all(
                    any(completed.get(pid, float("inf")) < t + 1 - self.feedback
                        and completed[pid] < t for pid in alternatives)
                    for alternatives in copies):
                del self.old[key]
        if self.old:
            return arrivals
        ready = tuple(replace(p, arrival=t) for batch in self.pending for p in batch)
        self.pending.clear()
        if t >= self.until:
            self.waiting = False
        return (*arrivals, *ready)


class SeedRun:
    def __init__(self, cell, scenario, seed):
        self.cell = cell
        self.seed = seed
        self.slot = scenario.radio.slot_ms
        self.anchor = scenario.traffic.cutover
        trace = scenario.channel.build(scenario.stop, cell.rivals + 1,
                                       scenario.radio.max_mcs, seed + 102039)
        loaded, capacity, minimum, attained = xr_load(scenario, trace, cell.load)
        self.control = Episode.build(loaded, seed, trace=trace)
        self.specs = {weight: Spec(f"EDF-drop-530@{weight:g}", "EDF-drop",
                                   drop_margin=RAN_DROP_MARGIN, weight=weight)
                      for weight in WEIGHTS}
        self.warm = self.control.warmup(log=True)
        self.attainable = attained and capacity > 0
        self.solo_capacity = capacity
        self.minimum_load = minimum
        self.realized_load = realized_xr_load(self.control, capacity, cell.load)["realized_pre_cutover_load"]
        protected, rival = defaultdict(list), defaultdict(list)
        self.other = tuple(p for p in self.control.packets if p.ue)
        for p in self.control.packets:
            if p.frame is not None:
                (rival if p.ue else protected)[p.ue, p.frame].append(p)
        self.frames = tuple(Frame(g[0].release, g[0].deadline, sum(p.size for p in g), tuple(g))
                            for g in protected.values())
        self.rival_frames = tuple(tuple(g) for g in rival.values())
        self.releases = tuple(f.release for f in self.frames)
        self.traffic = loaded.traffic
        self.penalty = slots(cell.x, self.slot)
        self.limit = self.anchor + slots(cell.limit, self.slot)
        self.model = StateMigration(cell.mb, cell.dynamic, cell.mb * cell.dynamic * 50,
                                    cell.bw, cell.overhead)
        self.copy = timeline(self.model, self.anchor, self.limit, self.releases, self.slot, cell.fps)
        self.prepared = self.anchor + self.copy.first_complete
        self.buffered = bisect_left(self.releases, self.prepared) - bisect_left(self.releases, self.anchor)
        nominal_inputs = self.copy.first_complete * self.slot * cell.fps / 1000
        self.replay_ms = replay_mean(cell.warm, cell.fps, nominal_inputs) * replay_multiplier(cell.cv, seed)
        self.ready = self.prepared + slots(self.replay_ms, self.slot)
        self.lookback = self.anchor - slots(50, self.slot)
        self.ends = {w: self.anchor + slots(cell.change_bound + w, self.slot) for w in WINDOWS}
        self.score_frames = {w: tuple(i for i, f in enumerate(self.frames)
                                      if self.lookback <= f.release <= end) for w, end in self.ends.items()}
        self.score_rivals = {w: tuple(g for g in self.rival_frames
                                     if self.lookback <= g[0].release <= end) for w, end in self.ends.items()}
        self.be_releases = {p.id: p.release for p in self.other if p.deadline is None}
        self.next_pid = len(self.control.packets)
        self.nominal = Route(tuple((f.release + self.traffic.path_a,) for f in self.frames))
        self.route_cache = {}
        self.controls = {}
        self.forecast_cache = {}
        self.slot_runs = 0
        radio = loaded.radio
        capacity_by_slot = [radio.capacities(trace[t][0], radio.symbols(t))[radio.prbs]
                            for t in range(loaded.stop)]
        prefix = [0]
        for cap in capacity_by_slot:
            prefix.append(prefix[-1] + cap)
        self.solo_prefix = prefix
        self.source = [(f.release, f.size, i) for i, f in enumerate(self.frames)]

    def forecast(self, start, deadline, observed, mode="peak"):
        if start > deadline:
            return 0
        key = start, deadline, observed, mode
        if key not in self.forecast_cache:
            radio = self.control.scenario.radio
            trace = self.control.trace
            if mode == "peak":
                cqi = radio.max_mcs
            elif mode == "trailing":
                cqi = int(median([trace[t][0] for t in range(max(0, observed - slots(4, self.slot)), observed)]))
            else:
                cqi = trace[max(0, observed - 1)][0]
            value = sum(radio.capacities(cqi, radio.symbols(t))[radio.prbs]
                        for t in range(start, deadline + 1))
            self.forecast_cache[key] = value
        return self.forecast_cache[key]

    def fixed(self, cut, **kwargs):
        return Plan(cut, self.ready, max(0, cut - self.prepared), **kwargs)

    def action(self, family, options):
        if family == "B1":
            original = decide("B1", options, self.model, self.copy, self.traffic,
                              self.slot, self.penalty, 1, self.anchor - 1)
            return Plan(original.commit, original.commit + original.downtime, 0,
                        downtime=original.downtime)
        cap_ms, value = options
        cut = min(self.limit, self.prepared + slots(cap_ms, self.slot))
        hold = slots(self.cell.hold, self.slot)
        if family == "B3":
            return self.fixed(cut, copy_rule=value)
        if family == "B3h":
            return self.fixed(cut, hold="marker", hold_slots=slots(value, self.slot))
        if family == "B3t":
            return self.fixed(cut, hold="timer", hold_slots=slots(value, self.slot))
        estimator = "trailing" if family == "M2q" else "observed"
        margin = slots(value, self.slot)
        for frame in self.frames[bisect_left(self.releases, self.ready):bisect_right(self.releases, cut)]:
            start = frame.release + self.traffic.path_b
            if self.forecast(start, frame.deadline - margin, frame.release, estimator) >= frame.size:
                cut = frame.release
                break
        if family == "M1":
            return self.fixed(cut, hold="marker" if hold else "none", hold_slots=hold)
        return self.fixed(cut, hold="drain" if hold else "none", copy_rule="deadline",
                          early_terminal=family == "M2e")

    def route(self, plan):
        """Map each logical frame to physical copies with one shared release clock."""
        if plan.downtime:
            migration = MigrationPlan(self.anchor, plan.cut, plan.downtime, self.penalty)
            traffic = replace(self.traffic, generator="G3", migration=migration)
            return Route(tuple(() if at is None else (at,) for _, _, at, _, _ in
                               protected_deliveries(traffic, self.source, self.slot)))

        traffic = self.traffic
        cut = plan.cut
        first_new = next((f.release + traffic.path_b for f in self.frames
                          if f.release >= max(cut, plan.ready)), None)
        latest_old = max((f.release + traffic.path_a + (self.penalty if f.release >= self.anchor else 0)
                          for f in self.frames if f.release < cut), default=cut - 1)
        flush = first_new
        if first_new is not None and plan.hold == "marker":
            flush = marker_floor(first_new, latest_old, plan.hold_slots)
        elif first_new is not None and plan.hold == "timer":
            flush = first_new + plan.hold_slots
        arrivals, held, old, terminal = [], [], [], []
        for idx, f in enumerate(self.frames):
            previous = f.release < cut
            old_eta = f.release + traffic.path_a + (self.penalty if f.release >= self.anchor else 0)
            new_eta = f.release + traffic.path_b
            copies = []
            if previous:
                copies.append(old_eta)
            if f.release >= plan.ready:
                if previous and plan.copy_rule != "source":
                    copies.append(new_eta)
                elif not previous:
                    copies.append(max(new_eta, flush))
            if plan.copy_rule == "deadline" and f.release + traffic.path_a >= self.anchor:
                # Choose the first actually arriving copy with a physically usable
                # budget. Known TDD geometry and peak TBS give a safe drop bound.
                legal = sorted(set(copies))
                copies = [at for at in legal if self.forecast(at, f.deadline, at) >= f.size][:1]
                if not copies and previous and legal:
                    terminal.append((idx, min(legal)))
            if plan.hold == "drain":
                if previous and f.deadline >= cut:
                    old.append(idx)
                elif not previous and copies:
                    held.append(idx)
            arrivals.append(tuple(copies))
        return Route(tuple(arrivals), tuple(held), tuple(old), tuple(terminal) if plan.early_terminal else (),
                     cut + slots(1, self.slot) if held else 0)

    def solo_bound(self, route, w):
        return sum(any(at <= f.deadline and self.solo_prefix[f.deadline + 1] - self.solo_prefix[at] >= f.size
                       for at in route.arrivals[i])
                   for i in self.score_frames[w] for f in (self.frames[i],))

    def run_route(self, route, weight):
        if route == self.nominal:
            return self.control_score(weight)
        key = route, weight
        if key in self.route_cache:
            return self.route_cache[key]
        packets, arrivals, by_frame = [], defaultdict(list), []
        holds, duplicate_map = defaultdict(list), {}
        next_id = self.next_pid
        held = set(route.held)
        for i, (f, times) in enumerate(zip(self.frames, route.arrivals, strict=True)):
            physical = []
            for copy, at in enumerate(times):
                batch = []
                for p in f.pdus:
                    packet = replace(p, arrival=at, id=next_id if copy else p.id)
                    if copy:
                        duplicate_map[packet.id] = p.id
                        next_id += 1
                    batch.append(packet)
                physical.append(tuple(batch))
                packets.extend(batch)
                if i in held:
                    holds[at].append(tuple(batch))
                else:
                    arrivals[at].extend(batch)
            if not physical:
                packets.extend(f.pdus)
            by_frame.append(tuple(physical))
        # Shared competitors are already in the control; the protected path is replaced.
        arrivals_by_slot = defaultdict(list)
        for p in self.other:
            arrivals_by_slot[p.arrival].append(p)
        for at, ps in arrivals.items():
            arrivals_by_slot[at].extend(ps)
        records = {t: tuple(sorted(ps, key=lambda p: p.id)) for t, ps in arrivals_by_slot.items()}
        episode = replace(self.control, packets=(*packets, *self.other), arrivals=records)
        gate = None
        if holds:
            terminal = dict(route.terminal)
            old = {(self.frames[i].deadline, i):
                   tuple(tuple(copy[j].id for copy in by_frame[i])
                         for j in range(len(self.frames[i].pdus))) for i in route.old}
            gate = DrainGate(holds, old, slots(1, self.slot), route.manifest_at)
            if terminal:
                lookup = defaultdict(list)
                for i, t in terminal.items():
                    lookup[t].append((self.frames[i].deadline, i))
                drain = gate

                def gate(t, ps, completions):
                    for key in lookup.get(t, ()):
                        drain.old.pop(key, None)
                    return drain(t, ps, completions)
        run = episode.run(self.specs[weight], warm=self.warm, ingress=gate)
        self.slot_runs += 1
        delivered = run.completed
        met = tuple(bool(copies) and all(
            any(delivered.get(copy[j].id, float("inf")) <= f.deadline for copy in copies)
            for j in range(len(f.pdus))) for f, copies in zip(self.frames, by_frame, strict=True))
        score = self.score(met, run, duplicate_map, by_frame)
        self.route_cache[key] = score
        return score

    def control_score(self, weight):
        if weight not in self.controls:
            run = self.control.run(self.specs[weight], warm=self.warm)
            self.slot_runs += 1
            met = tuple(all(run.completed.get(p.id, float("inf")) <= f.deadline for p in f.pdus)
                        for f in self.frames)
            self.controls[weight] = self.score(met, run, {}, ())
        return self.controls[weight]

    def score(self, met, run, duplicate_map, by_frame):
        done = run.completed
        rival_met = {}
        for g in self.rival_frames:
            rival_met[g[0].ue, g[0].frame] = all(done.get(p.id, float("inf")) <= p.deadline for p in g)
        served = defaultdict(int)
        duplicate_ids = duplicate_map.keys() | set(duplicate_map.values())
        for _, event, pid, amount in run.events:
            if event == "serve" and (pid in duplicate_ids or pid in self.be_releases):
                served[pid] += amount
        score = {}
        for w in WINDOWS:
            ids, rivals = self.score_frames[w], self.score_rivals[w]
            score[w] = dict(met=sum(met[i] for i in ids), offered=len(ids),
                            rival_met=sum(rival_met[g[0].ue, g[0].frame] for g in rivals),
                            rival_offered=len(rivals),
                            be_bytes=sum(amount for pid, amount in served.items() if pid in self.be_releases
                                         and self.lookback <= self.be_releases[pid] <= self.ends[w]),
                            be_offered_bytes=sum(p.size for p in self.other if p.id in self.be_releases
                                                 and self.lookback <= p.release <= self.ends[w]),
                            dup_air_bytes=sum(min(served.get(copy.id, 0), served.get(p.id, 0))
                                              for i in ids if by_frame and len(by_frame[i]) == 2
                                              for p, copy in zip(*by_frame[i], strict=True)),
                            dup_gnb_bytes=sum(self.frames[i].size for i in ids
                                              if by_frame and len(by_frame[i]) == 2))
        return score

    def evaluate(self, plan, weight):
        return self.run_route(self.route(plan), weight)

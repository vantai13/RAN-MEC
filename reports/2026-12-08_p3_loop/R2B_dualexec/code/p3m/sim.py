"""Slot loop, common warm-up, FIFO segmentation and optional HARQ."""

from collections import deque
from dataclasses import dataclass, field, replace
from itertools import combinations
from random import Random

from .policies import LoanSignal, Policy, RR, View
from .traffic import Packet, generate, index_arrivals, pending_packet, scheduler_deadline, score_units


@dataclass
class FIFO:
    entries: deque = field(default_factory=deque)
    bytes: int = 0

    def push(self, p):
        self.entries.append([p, p.size])
        self.bytes += p.size

    def consume(self, limit, t, u, completed, log):
        used = min(limit, self.bytes)
        self.bytes -= used
        remaining = used
        while self.entries and remaining:
            p, left = self.entries[0]
            assert p.arrival <= t and p.ue == u
            served = min(remaining, left)
            remaining -= served
            if log is not None:
                log.append((t, "serve", p.id, served))
            if left == served:
                self.entries.popleft()
                completed[p.id] = t
            else:
                self.entries[0][1] -= served
        return used

    def drop(self, ids, slot, dropped, log, reason="policy"):
        kept = deque()
        for p, left in self.entries:
            if p.id in ids:
                dropped[p.id] = (slot, reason)
                self.bytes -= left
                if log is not None:
                    log.append((slot, "drop", p.id, left))
            else:
                kept.append([p, left])
        self.entries = kept

    def pending(self, t=None, limit=None):
        output = []
        for p, left in self.entries:
            output.append(pending_packet(p, left, p.arrival if t is None else t))
            if limit is not None:
                limit -= left
                if limit <= 0:
                    break
        return tuple(output)


@dataclass(frozen=True)
class Retransmission:
    due: int
    prbs: int
    payload: int
    attempts: int = 0


@dataclass
class Result:
    completed: dict = field(default_factory=dict)
    dropped: dict = field(default_factory=dict)
    offered: tuple = ()
    events: list | None = None
    grants: list = field(default_factory=list)
    loan_enabled: list = field(default_factory=list)
    loans: list = field(default_factory=list)
    plan_modes: dict = field(default_factory=dict)
    expiry: int | None = None
    ack: int | None = None
    capacity_checks: int = 0


@dataclass
class State:
    queues: tuple[FIFO, ...]
    result: Result
    retx: dict
    cohort_settled: int | None = None
    discarded_frames: set = field(default_factory=set)


@dataclass(frozen=True)
class Episode:
    scenario: object
    seed: int
    packets: tuple[Packet, ...]
    omitted: frozenset[int]
    trace: tuple[tuple[int, ...], ...]
    arrivals: dict
    score_ids: frozenset[int]
    cohort: tuple[Packet, ...]
    units: dict

    @classmethod
    def build(cls, scenario, seed, packets=None, omitted=None, trace=None, *, frame_deadlines=None):
        reference = None
        if packets is None:
            packets, omitted = generate(scenario, seed, frame_deadlines)
            traffic = scenario.traffic
            nominal = replace(traffic, pace=None, pace_always=False, pace_delay=0,
                              suppress_duplicates=False, stale_edge=False)
            if nominal != traffic:
                if scenario.t0 > traffic.cutover:
                    raise ValueError("Edge interventions must start after the shared warm-up")
                reference, _ = generate(replace(scenario, traffic=nominal), seed, frame_deadlines)
        elif scenario.traffic.mode == "xr":
            packets = tuple(packets)
            deadlines = {}
            for packet in packets:
                if packet.frame is not None:
                    key = packet.ue, packet.frame
                    if deadlines.setdefault(key, packet.deadline) != packet.deadline:
                        raise ValueError("Every PDU of a frame must have the same deadline")
        if omitted is None:
            omitted = frozenset()
        if trace is None:
            trace = scenario.channel.build(scenario.stop, scenario.traffic.competitors + 1,
                                           scenario.radio.max_mcs, seed + 102039)
        reference = tuple(packets) if reference is None else reference
        frames = scenario.traffic.mode == "xr"
        if frames:
            all_units = score_units(reference, {p.logical for p in reference if p.deadline is not None}, True)
            score = frozenset(logical for members in all_units.values()
                              if scenario.score_start <= min(p.release for ps in members.values() for p in ps)
                              < scenario.score_end
                              and max(p.deadline for ps in members.values() for p in ps) < scenario.stop
                              for logical in members)
        else:
            score = frozenset(p.logical for p in reference if p.deadline is not None and p.deadline < scenario.stop
                              and scenario.score_start <= p.arrival < scenario.score_end)
        trip = scenario.traffic.cutover
        # The edge announces old-replica releases at cutover. Only IDs whose
        # ingress is already observable at cutover enter the receiver/expiry gate.
        cohort = tuple(p for p in packets if p.kind == "inherited"
                       and p.release - (scenario.traffic.mode == "old") < trip
                       and p.arrival <= trip and p.id not in omitted
                       and p.deadline is not None and p.deadline >= trip)
        return cls(scenario, seed, tuple(packets), frozenset(omitted), tuple(trace),
                   index_arrivals(packets, omitted), score, cohort, score_units(packets, score, frames))

    def frame_deadlines(self):
        return {(p.ue, p.frame): p.deadline for p in self.packets if p.frame is not None}

    def matching_control(self):
        s = self.scenario
        # Generate the control's deadline anchors from its own unpaced trace.
        return Episode.build(replace(s, traffic=replace(s.traffic, generator="none")),
                             self.seed, trace=self.trace)

    def initialize(self, log=False):
        return State(tuple(FIFO() for _ in self.trace[0]),
                     Result(offered=self.packets, events=[] if log else None,
                            dropped={p.id: (p.release, "expired-at-edge")
                                     for p in self.packets if p.id in self.omitted}), {})

    def warmup(self, incumbent=RR, log=False):
        state = self.initialize(log)
        policy = Policy(incumbent, self.scenario)
        self.advance(state, policy, 0, self.scenario.t0)
        return state, policy

    def run(self, spec, *, incumbent=RR, log=False, warm=None, ingress=None):
        if warm is None:
            state, baseline = self.warmup(incumbent, log)
        else:
            initial, baseline = warm
            raw = initial.result
            dropped = {i: item for i, item in raw.dropped.items() if item[1] != "expired-at-edge"}
            dropped.update({p.id: (p.release, "expired-at-edge") for p in self.packets if p.id in self.omitted})
            output = replace(raw, offered=self.packets, completed=raw.completed.copy(), dropped=dropped,
                             grants=raw.grants.copy(), loans=raw.loans.copy(),
                             loan_enabled=raw.loan_enabled.copy(),
                             events=None if raw.events is None else raw.events.copy())
            queues = tuple(FIFO(deque(item.copy() for item in q.entries), q.bytes) for q in initial.queues)
            state = State(queues, output, initial.retx.copy(), initial.cohort_settled, initial.discarded_frames.copy())
        throughput = baseline.historical_throughput(spec.pf_ms, state.result.grants)
        policy = Policy(spec, self.scenario, throughput=throughput,
                        cursor=baseline.cursor, rates=baseline.rates.copy())
        self.advance(state, policy, self.scenario.t0, self.scenario.stop, ingress=ingress)
        state.result.plan_modes = policy.plan_modes
        return state.result

    def oracle_inputs(self, *, incumbent=RR):
        pending, _, done, _ = self.oracle_data(incumbent=incumbent)
        return pending, sum(done)

    def oracle_data(self, *, incumbent=RR, warm=None):
        from .metrics import on_time
        s = self.scenario
        nominal = replace(s.traffic, pace=None, pace_always=False, pace_delay=0,
                          suppress_duplicates=False, stale_edge=False)
        if s.traffic != nominal:
            baseline = Episode.build(replace(s, traffic=nominal), self.seed, trace=self.trace,
                                     frame_deadlines=self.frame_deadlines())
            return replace(baseline, units={unit: baseline.units[unit] for unit in self.units}).oracle_data(
                incumbent=incumbent)
        state, _ = self.warmup(incumbent) if warm is None else warm
        required = {}
        done = [0, 0]  # protected, competitor
        for unit, members in self.units.items():
            remaining = {logical for logical, copies in members.items()
                         if not any(on_time(p, state.result.completed) for p in copies)}
            if remaining:
                required[unit] = remaining
            else:
                p = next(iter(members.values()))[0]
                done[int(p.ue != 0)] += 1
        ids = {logical for members in required.values() for logical in members}
        pending = [p for q in state.queues for p in q.pending(s.t0) if p.logical in ids]
        pending.extend(p for p in self.packets if s.t0 <= p.arrival < s.stop
                       and p.logical in ids and p.id not in self.omitted)
        rho = self.harq_bound_rates() if s.harq else None
        return tuple(pending), required, tuple(done), rho

    def harq_bound_rates(self):
        """Optimistic HARQ delivery opportunities with the same failure trace.

        A failed first TX cannot deliver in that slot. A possible retry may
        deliver after ACK/processing if a failed precursor could have existed.
        Relax prerequisite resource consumption, buffers, and conflicts.
        """
        s, radio = self.scenario, self.scenario.radio
        failed = [False] * len(self.trace[0])
        due = [[] for _ in failed]
        rates = []
        for t, row in enumerate(self.trace):
            options = []
            for u, mcs in enumerate(row):
                rho = radio.rho(mcs, radio.symbols(t))
                if due[u] and due[u][0] <= t:
                    failed[u] = True
                if rho and harq_fails(self.seed, t, u, s.bler):
                    options.append(rho if failed[u] and s.harq_retries else 0.0)
                    if not due[u]:
                        due[u].append(harq_due(s, t))
                else:
                    options.append(rho)
            rates.append(tuple(options))
        return tuple(rates)

    def advance(self, state, policy, start, stop, *, ingress=None):
        s, radio = self.scenario, self.scenario.radio
        result = state.result
        groups = radio.groups(policy.spec.partial)
        uses_gate = s.traffic.generator != "none" and policy.spec.loan in ("expiry", "receiver")
        expiry = max((p.deadline + 1 for p in self.cohort), default=s.traffic.cutover)
        future = ()
        if (policy.spec.method == "MPC" and policy.spec.uses_plan and s.announce
                and s.traffic.generator != "none"):
            future = policy.forecast_arrivals(self.packets, self.omitted, self.seed)
        for t in range(start, stop):
            caps = tuple(radio.capacities(m, radio.symbols(t)) for m in self.trace[t])
            arrivals = self.arrivals.get(t, ())
            if ingress is not None:
                arrivals = ingress(t, arrivals, result.completed)
            for p in arrivals:
                queue = state.queues[p.ue]
                ingress_budget = s.bridge.ingress_budget if s.bridge is not None else None
                if (ingress_budget is not None and p.ue == 0 and p.ingress is not None
                        and p.ingress >= s.traffic.cutover and p.deadline + 1 - p.ingress < ingress_budget):
                    result.dropped[p.id] = (t, "gnb-ingress-budget")
                elif p.frame is not None and (p.ue, p.frame) in state.discarded_frames:
                    result.dropped[p.id] = (t, "policy-frame")
                elif p.kind != "background" and s.queue_limit is not None and queue.bytes + p.size > s.queue_limit:
                    result.dropped[p.id] = (t, "queue-limit")
                else:
                    queue.push(p)
                if result.events is not None:
                    result.events.append((t, "arrive", p.id, p.size))
            gate_visible = uses_gate and t >= s.traffic.cutover
            if gate_visible and state.cohort_settled is None:
                if all(p.deadline < t or p.id in result.completed for p in self.cohort):
                    state.cohort_settled = t
            if gate_visible:
                result.expiry = expiry
                if state.cohort_settled is not None and t >= state.cohort_settled + s.lending.feedback:
                    result.ack = state.cohort_settled + s.lending.feedback
            signal = LoanSignal(expiry, result.ack) if gate_visible else None
            announced = future if t >= s.traffic.cutover + policy.spec.signal_delay else ()
            self.slot(state, policy, t, caps, groups, signal, announced)

    def slot(self, state, policy, t, caps, groups, signal, announced):
        result, queues = state.result, state.queues
        s = self.scenario
        has_dl = s.radio.capacities(s.radio.max_mcs, s.radio.symbols(t))[-1] > 0
        available = list(range(len(groups))) if has_dl else []
        grant_bytes = [0] * len(queues)
        served = [0] * len(queues)
        used_air = [0] * len(queues)
        assigned_prbs = [0] * len(queues)
        # Block the UE's new transmissions until its outstanding payload is delivered.
        blocked = frozenset(state.retx)
        for u, retx in sorted(state.retx.items(), key=lambda pair: (pair[1].due, pair[0])):
            if retx.due > t:
                continue
            chosen = matching_groups(available, groups, retx.prbs)
            if chosen is None:
                continue
            available = [i for i in available if i not in chosen]
            assigned_prbs[u] = retx.prbs
            grant_bytes[u] = caps[u][retx.prbs]
            used_air[u] = min(retx.payload, grant_bytes[u])
            if grant_bytes[u] >= retx.payload:
                served[u] = queues[u].consume(retx.payload, t, u, result.completed, result.events)
                del state.retx[u]
                event = "harq-retry"
            elif retx.attempts + 1 < s.harq_retries:
                state.retx[u] = replace(retx, due=harq_due(s, t), attempts=retx.attempts + 1)
                event = "harq-retry-fail"
            else:
                affected, left = set(), retx.payload
                for packet, size in queues[u].entries:
                    if left <= 0:
                        break
                    affected.add(packet.id)
                    left -= size
                queues[u].drop(affected, t, result.dropped, result.events, "harq-exhausted")
                del state.retx[u]
                event = "harq-exhausted"
            if result.events is not None:
                result.events.append((t, event, u, retx.prbs))

        if s.bridge is not None and s.bridge.discard_at_gnb:
            for u, queue in enumerate(queues):
                if u in blocked:
                    continue
                ids = set()
                for p, _ in queue.entries:
                    deadline = scheduler_deadline(p)
                    if deadline is not None and deadline < t:
                        ids.add(p.id)
                        if p.frame is not None:
                            state.discarded_frames.add((u, p.frame))
                if ids:
                    queue.drop(ids, t, result.dropped, result.events, "gnb-deadline")
        if policy.spec.discard_timer is not None and s.bridge is None:
            for u, queue in enumerate(queues):
                if u not in blocked:
                    ids = set()
                    for p, remaining in queue.entries:
                        if t - p.arrival < policy.spec.discard_timer:
                            break
                        if p.kind != "background" and remaining == p.size:
                            ids.add(p.id)
                    if ids:
                        queue.drop(ids, t, result.dropped, result.events, "pdcp-timer")

        def current_view():
            if policy.spec.method in ("EDF-drop", "shed", "MPC"):
                pending = tuple(q.pending() for q in queues)
            elif policy.spec.sees_deadlines:
                pending = tuple(q.pending(limit=caps[u][-1]) if caps[u][-1] else ()
                                for u, q in enumerate(queues))
            else:
                pending = ((),) * len(queues)
            return View(t, tuple(q.bytes for q in queues), caps, groups, tuple(available),
                        blocked, self.trace[t], pending,
                        tuple(t - q.entries[0][0].arrival if q.entries else 0 for q in queues),
                        tuple(bool(q.entries and scheduler_deadline(q.entries[0][0]) is not None) for q in queues)
                        if policy.spec.method == "EXP-rule" else ())

        view = current_view()
        to_drop = frozenset(policy.drops(view))
        if to_drop:
            discarded = {(p.ue, p.frame) for q in queues for p, _ in q.entries
                         if p.id in to_drop and p.frame is not None}
            state.discarded_frames.update(discarded)
            for u, q in enumerate(queues):
                if u not in blocked:
                    ids = to_drop | {p.id for p, _ in q.entries if (u, p.frame) in discarded}
                    q.drop(ids, t, result.dropped, result.events)
            view = current_view()
        grants, enabled, borrowed = policy.allocate(view, signal, announced)
        assert set(grants) <= set(available) and all(u not in blocked for u in grants.values())
        for i, u in grants.items():
            assigned_prbs[u] += groups[i]
        for u, queue in enumerate(queues):
            if u in blocked or assigned_prbs[u] == 0:
                continue
            capacity = caps[u][assigned_prbs[u]]
            grant_bytes[u] = capacity
            used_air[u] = min(capacity, queue.bytes)
            fails = (s.harq and used_air[u] > 0
                     and harq_fails(self.seed, t, u, s.bler))
            if fails:
                if s.harq_retries:
                    state.retx[u] = Retransmission(harq_due(s, t), assigned_prbs[u], used_air[u])
                else:
                    left, ids = used_air[u], set()
                    for packet, size in queue.entries:
                        if left <= 0:
                            break
                        ids.add(packet.id)
                        left -= size
                    queue.drop(ids, t, result.dropped, result.events, "harq-exhausted")
                if result.events is not None:
                    result.events.append((t, "harq-fail", u, assigned_prbs[u]))
            else:
                served[u] = queue.consume(capacity, t, u, result.completed, result.events)
        assert sum(assigned_prbs) <= (s.radio.prbs if has_dl else 0)
        assert all(0 <= a <= b <= c for a, b, c in zip(served, used_air, grant_bytes, strict=True))
        result.capacity_checks += 1
        result.grants.append((t, tuple(assigned_prbs), tuple(grant_bytes), tuple(used_air), tuple(served)))
        if enabled:
            result.loan_enabled.append(t)
        if borrowed:
            result.loans.append((t, borrowed))
        policy.observe(served, caps)


def harq_fails(seed, t, ue, bler):
    return Random(f"{seed}:{t}:{ue}:HARQ").random() < bler


def harq_due(scenario, t):
    ack = t + scenario.harq_delay
    if scenario.radio.mode == "NR" and scenario.harq_processing:
        # Model PUCCH in the first full-UL slot at or after the K1 offset.
        pattern = scenario.radio.tdd
        if 0 in pattern:
            while pattern[ack % len(pattern)] != 0:
                ack += 1
    return ack + scenario.harq_processing


def matching_groups(available, groups, target):
    """RBGs have at most two partial sizes; choose those before filling full groups."""
    size = max(groups, default=0)
    if not size:
        return None
    full = [i for i in available if groups[i] == size]
    partial = [i for i in available if groups[i] != size]
    for count in range(len(partial) + 1):
        for subset in combinations(partial, count):
            rest = target - sum(groups[i] for i in subset)
            if rest >= 0 and rest % size == 0 and rest // size <= len(full):
                return tuple(full[:rest // size]) + subset
    return None

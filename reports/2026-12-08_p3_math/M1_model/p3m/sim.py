"""Slot loop, common warm-up, FIFO segmentation and optional HARQ."""

from collections import deque
from dataclasses import dataclass, field, replace
from itertools import combinations
from random import Random

from .policies import LoanSignal, Policy, RR, View
from .traffic import Packet, generate, index_arrivals, pending_packet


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

    def drop(self, ids, slot, dropped, log):
        kept = deque()
        for p, left in self.entries:
            if p.id in ids:
                dropped[p.id] = (slot, "policy")
                self.bytes -= left
                if log is not None:
                    log.append((slot, "drop", p.id, left))
            else:
                kept.append([p, left])
        self.entries = kept

    def pending(self, t=None):
        return tuple(pending_packet(p, left, p.arrival if t is None else t)
                     for p, left in self.entries)


@dataclass(frozen=True)
class Retransmission:
    due: int
    prbs: int
    payload: int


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

    @classmethod
    def build(cls, scenario, seed, packets=None, omitted=None, trace=None):
        unpaced = None
        if packets is None:
            packets, omitted = generate(scenario, seed)
            if scenario.traffic.pace is not None or scenario.traffic.pace_delay:
                nominal = replace(scenario, traffic=replace(scenario.traffic, pace=None, pace_delay=0))
                unpaced, _ = generate(nominal, seed)
        if omitted is None:
            omitted = frozenset()
        if trace is None:
            trace = scenario.channel.build(scenario.stop, scenario.traffic.competitors + 1,
                                           scenario.radio.max_mcs, seed + 102039)
        score = frozenset(p.logical for p in (packets if unpaced is None else unpaced) if p.deadline is not None
                          and scenario.score_start <= p.arrival < scenario.score_end)
        trip = scenario.traffic.cutover
        cohort = tuple(p for p in packets if p.kind == "inherited" and p.deadline is not None
                       and p.deadline >= trip)
        return cls(scenario, seed, tuple(packets), frozenset(omitted), tuple(trace),
                   index_arrivals(packets, omitted), score, cohort)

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

    def run(self, spec, *, incumbent=RR, log=False):
        state, baseline = self.warmup(incumbent, log)
        policy = Policy(spec, self.scenario, throughput=baseline.throughput.copy(),
                        cursor=baseline.cursor)
        self.advance(state, policy, self.scenario.t0, self.scenario.stop)
        state.result.plan_modes = policy.plan_modes
        return state.result

    def oracle_inputs(self, *, incumbent=RR):
        from .metrics import on_time
        s = self.scenario
        state, _ = self.warmup(incumbent)
        done = {p.logical for p in self.packets if p.logical in self.score_ids
                and on_time(p, state.result.completed)}
        pending = [p for q in state.queues for p in q.pending(s.t0)
                   if p.logical in self.score_ids and p.logical not in done]
        pending.extend(p for p in self.packets if s.t0 <= p.arrival < s.stop
                       and p.logical in self.score_ids and p.logical not in done and p.id not in self.omitted)
        return tuple(pending), len(done)

    def advance(self, state, policy, start, stop):
        s, radio = self.scenario, self.scenario.radio
        result = state.result
        groups = radio.groups(policy.spec.partial)
        uses_gate = policy.spec.loan in ("expiry", "receiver")
        expiry = max((p.deadline + 1 for p in self.cohort), default=s.traffic.cutover)
        if uses_gate:
            result.expiry = expiry
        future = tuple(p for p in self.packets if p.kind == "new" and p.id not in self.omitted
                       and p.arrival < s.stop) if policy.spec.method == "MPC" and policy.spec.uses_plan and s.announce else ()
        for t in range(start, stop):
            caps = tuple(radio.capacities(m, radio.symbols(t)) for m in self.trace[t])
            for p in self.arrivals.get(t, ()):
                queue = state.queues[p.ue]
                if p.kind != "background" and s.queue_limit is not None and queue.bytes + p.size > s.queue_limit:
                    result.dropped[p.id] = (t, "queue-limit")
                else:
                    queue.push(p)
                if result.events is not None:
                    result.events.append((t, "arrive", p.id, p.size))
            if uses_gate and t >= s.traffic.cutover and state.cohort_settled is None:
                if all(p.deadline < t or p.id in result.completed for p in self.cohort):
                    state.cohort_settled = t
                    result.ack = t + s.lending.feedback
            signal = LoanSignal(expiry, result.ack) if uses_gate else None
            announced = future if t >= s.traffic.cutover else ()
            self.slot(state, policy, t, caps, groups, signal, announced)

    def slot(self, state, policy, t, caps, groups, signal, announced):
        result, queues = state.result, state.queues
        s = self.scenario
        available = list(range(len(groups))) if any(row[-1] for row in caps) else []
        grant_bytes = [0] * len(queues)
        served = [0] * len(queues)
        used_air = [0] * len(queues)
        assigned_prbs = [0] * len(queues)
        # Block the UE's new transmissions until its outstanding payload is delivered.
        blocked = frozenset(state.retx)
        for u, retx in sorted(state.retx.items(), key=lambda pair: (pair[1].due, pair[0])):
            if retx.due > t or caps[u][retx.prbs] < retx.payload:
                continue
            chosen = matching_groups(available, groups, retx.prbs)
            if chosen is not None:
                available = [i for i in available if i not in chosen]
                assigned_prbs[u] = retx.prbs
                grant_bytes[u] = caps[u][retx.prbs]
                used_air[u] = retx.payload
                served[u] = queues[u].consume(retx.payload, t, u, result.completed, result.events)
                del state.retx[u]
                if result.events is not None:
                    result.events.append((t, "harq-retry", u, retx.prbs))

        def current_view():
            pending = tuple(q.pending() if policy.spec.sees_deadlines else () for q in queues)
            return View(t, tuple(q.bytes for q in queues), caps, groups, tuple(available),
                        blocked, self.trace[t], pending)

        view = current_view()
        to_drop = frozenset(policy.drops(view))
        if to_drop:
            for q in queues:
                q.drop(to_drop, t, result.dropped, result.events)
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
                     and Random(f"{self.seed}:{t}:{u}:HARQ").random() < s.bler)
            if fails:
                state.retx[u] = Retransmission(t + s.harq_delay, assigned_prbs[u], used_air[u])
                if result.events is not None:
                    result.events.append((t, "harq-fail", u, assigned_prbs[u]))
            else:
                served[u] = queue.consume(capacity, t, u, result.completed, result.events)
        assert sum(assigned_prbs) <= (s.radio.prbs if available or any(c[-1] for c in caps) else 0)
        assert all(0 <= a <= b <= c for a, b, c in zip(served, used_air, grant_bytes, strict=True))
        result.capacity_checks += 1
        result.grants.append((t, tuple(assigned_prbs), tuple(grant_bytes), tuple(used_air), tuple(served)))
        if enabled:
            result.loan_enabled.append(t)
        if borrowed:
            result.loans.append((t, borrowed))
        policy.observe(served)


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

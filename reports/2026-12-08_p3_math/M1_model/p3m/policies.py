"""Schedulers and explicit cutover controller inputs."""

from dataclasses import dataclass, field
from math import exp

from .config import MPC_MILP_MAX_EDGES, PF_ALPHA, PF_WINDOW_MS
from .oracle import solve


@dataclass(frozen=True)
class Spec:
    name: str
    method: str
    partial: bool = True
    aware: bool = True
    spare_protected: bool = False
    loan: str | None = None
    start: int | None = None
    groups: int | None = None
    pf_ms: float = PF_WINDOW_MS
    pf_alpha: float = PF_ALPHA
    drop_margin: int = 0
    horizon: int = 16
    period: int = 4
    uses_plan: bool = True

    @property
    def level(self):
        if self.loan:
            return "I0+A1" if self.method in ("RR", "PF") else "I1+A1"
        if self.method == "MPC":
            return "I2" if self.uses_plan else "I1"
        if self.method in ("EDF", "SMEC", "EDF-drop"):
            return "I1"
        if not self.aware:
            return "reproduction"
        return "I0"

    @property
    def sees_deadlines(self):
        return self.method in ("EDF", "SMEC", "EDF-drop", "MPC")


RR = Spec("RR", "RR")
STOCK = Spec("RR-ns3", "RR", partial=False, aware=False)


@dataclass(frozen=True)
class View:
    t: int
    queues: tuple[int, ...]
    capacities: tuple[tuple[int, ...], ...]
    groups: tuple[int, ...]
    available: tuple[int, ...]
    blocked: frozenset[int]
    mcs: tuple[int, ...]
    # For I0, every element is empty. For I1/I2, only packets currently at RLC.
    pending: tuple[tuple, ...]


@dataclass(frozen=True)
class LoanSignal:
    expiry: int
    ack: int | None


@dataclass
class Policy:
    spec: Spec
    scenario: object
    throughput: list[float] = field(default_factory=list)
    cursor: int = 0
    loan_used: int = 0
    plan: dict = field(default_factory=dict)
    next_plan: int = -1
    plan_modes: dict = field(default_factory=dict)

    def __post_init__(self):
        if self.spec.pf_ms <= 0 or self.spec.horizon < self.spec.period or self.spec.period < 1:
            raise ValueError("Invalid PF window or MPC horizon/period")
        if not self.throughput:
            self.throughput = [0.0] * (self.scenario.traffic.competitors + 1)

    def observe(self, served):
        if self.spec.method in ("PF", "SMEC"):
            step = 1 - exp(-self.scenario.radio.slot_ms / self.spec.pf_ms)
            for u, amount in enumerate(served):
                self.throughput[u] += step * (amount - self.throughput[u])

    def drops(self, view):
        if self.spec.method != "EDF-drop":
            return ()
        radio = self.scenario.radio
        upper = radio.max_mcs
        now = view.t
        drop = []
        for u, queue in enumerate(view.pending):
            if u in view.blocked:
                continue
            for p in queue:
                if p.deadline is None:
                    continue
                if p.deadline < now:
                    drop.append(p.id)
                    continue
                available = view.capacities[u][radio.prbs]
                available += sum(radio.capacities(upper, radio.symbols(t))[radio.prbs]
                                 for t in range(now + 1, p.deadline + 1))
                if p.size > available + self.spec.drop_margin:
                    drop.append(p.id)
        return tuple(drop)

    def pf_score(self, view, u):
        rate = view.capacities[u][-1]
        mean = self.throughput[u]
        return rate / mean ** self.spec.pf_alpha if mean > 0 else float("inf")

    def score(self, view, u, planned):
        method, t = self.spec.method, view.t
        size, rate = view.queues[u], view.capacities[u][-1]
        if method == "MW":
            return size * rate
        if method == "PF":
            return self.pf_score(view, u)
        head = view.pending[u][0]
        if method == "SMEC":
            if head.deadline is None:
                return self.pf_score(view, u)
            budget = (head.deadline - t) * self.scenario.radio.slot_ms
            return 1 / ((budget / 1000) ** 2 + 1e-8) if budget >= 0 else 1e8 - budget
        return (planned.get(u, 0), -(head.deadline if head.deadline is not None else float("inf")), rate)

    def update_plan(self, view, announced):
        t = view.t
        if t < self.next_plan:
            return
        end = min(self.scenario.stop, t + self.spec.horizon)
        self.next_plan = t + self.spec.period
        pending = [p for u, queue in enumerate(view.pending) if u not in view.blocked for p in queue]
        pending.extend(p for p in announced if t < p.arrival < end)
        # Only the public TDD mask varies within the horizon.
        constant_channel = dict.fromkeys(range(t, end), view.mcs)
        result = solve(pending, self.scenario.radio, constant_channel, t, end, want_plan=True,
                       max_edges=MPC_MILP_MAX_EDGES)
        self.plan = result.plan
        self.plan_modes[result.mode] = self.plan_modes.get(result.mode, 0) + 1

    def allocate(self, view, signal=None, announced=()):
        prbs = [0] * len(view.queues)
        grants = {}
        active = [u for u in range(len(view.queues)) if
                  view.queues[u] > 0 and u not in view.blocked and view.capacities[u][-1] > 0]
        if self.spec.method == "MPC":
            self.update_plan(view, announced)
        if not active or not view.available:
            return grants, False, 0
        order = sorted(active, key=lambda u: (u - self.cursor) % len(view.queues))
        groups = list(view.available)
        if self.spec.method == "RR" and not self.spec.aware:
            self.equal_split(view, order, groups, grants, prbs)
        else:
            planned = self.plan.get(view.t, {})
            for group in groups:
                eligible = [u for u in order if view.queues[u] > view.capacities[u][prbs[u]]]
                if not eligible:
                    break
                if self.spec.method == "RR":
                    u = eligible[0]
                    order = [item for item in order if item != u] + [u]
                else:
                    if self.spec.method == "MPC":
                        remaining = {u: planned.get(u, 0) - view.capacities[u][prbs[u]]
                                     for u in eligible if planned.get(u, 0) > view.capacities[u][prbs[u]]}
                    else:
                        remaining = {}
                    u = max(eligible, key=lambda ue: self.score(view, ue, remaining))
                grants[group] = u
                prbs[u] += view.groups[group]
        self.cursor = (self.cursor + 1) % len(view.queues)
        enabled = self.loan_enabled(view, signal)
        borrowed = self.lend(view, grants, prbs) if enabled else 0
        return grants, enabled, borrowed

    def equal_split(self, view, order, groups, grants, prbs):
        remaining = len(groups) % len(order)
        share = max(1, len(groups) // len(order))
        spare = (groups[-1] if self.spec.spare_protected and 0 in order
                 and remaining and view.groups[groups[-1]] < self.scenario.radio.rbg_size else None)
        # In stock ns-3, all full groups left over after floor division are idle.
        # With just the final-RBG artifact removed, use all groups, still without buffer fit.
        offset = 0
        for i, u in enumerate(order):
            extra = self.spec.partial and remaining and spare is None and i < remaining and len(groups) >= len(order)
            for group in groups[offset:offset + share + int(extra)]:
                if group != spare:
                    grants[group] = u
                    prbs[u] += view.groups[group]
            offset += share + int(extra)
        if spare is not None:
            grants[spare] = 0
            prbs[0] += view.groups[spare]

    def loan_enabled(self, view, signal):
        mode = self.spec.loan
        if mode is None:
            return False
        setting = self.scenario.lending
        t = view.t
        start = self.spec.start if self.spec.start is not None else setting.minimum_start
        if mode == "expiry":
            start = max(start, signal.expiry)
        elif mode == "receiver":
            possible = [signal.expiry] if setting.expiry_fallback else []
            if signal.ack is not None:
                possible.append(signal.ack)
            if not possible:
                return False
            start = max(start, min(possible))
        enabled = (start <= t < setting.end and self.loan_used < setting.budget
                   and view.queues[0] >= setting.threshold)
        self.loan_used += int(enabled)
        return enabled

    def lend(self, view, grants, prbs):
        limit = self.scenario.lending.groups if self.spec.groups is None else self.spec.groups
        reserve = self.scenario.lending.reserve
        borrowed = 0
        full_size = self.scenario.radio.rbg_size
        if 0 in view.blocked or not view.queues[0]:
            return 0
        for group, donor in list(grants.items()):
            if borrowed == limit or view.queues[0] <= view.capacities[0][prbs[0]]:
                break
            n = view.groups[group]
            if donor == 0 or n != full_size:
                continue
            donor_prbs = prbs[donor] - n
            if self.spec.spare_protected:
                donor_prbs -= donor_prbs % full_size
            if donor_prbs < full_size or view.capacities[donor][donor_prbs] < view.queues[donor] + reserve:
                continue
            grants[group] = 0
            prbs[0] += n
            prbs[donor] -= n
            borrowed += 1
        return borrowed

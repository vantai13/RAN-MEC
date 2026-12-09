"""Schedulers and explicit cutover controller inputs."""

from dataclasses import dataclass, field, replace
from heapq import heappop, heappush
from math import exp, log, sqrt
from random import Random

from .config import MPC_MILP_MAX_EDGES, PF_ALPHA, PF_WINDOW_MS
from .oracle import solve
from .traffic import scheduler_deadline, score_unit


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
    loan_floor: float | None = None
    pf_ms: float = PF_WINDOW_MS
    pf_alpha: float = PF_ALPHA
    drop_margin: int = 0
    horizon: int = 16
    period: int = 4
    uses_plan: bool = True
    weight: float = 1.0
    discard_timer: int | None = None
    forecast: str = "held"
    signal_delay: int = 0
    plan_error: float = 0.0
    qos_ms: float = 15.0
    qos_violation: float = 0.01
    exp_factor: float = 6.0
    exp_c: float = 1.0

    @property
    def level(self):
        if self.loan:
            return "I0+C" if self.method in ("RR", "PF") else "I1+A1"
        if self.method == "MPC":
            return "I2" if self.uses_plan else "I1"
        if self.method in ("EDF", "SMEC", "EDF-drop", "shed"):
            return "I1"
        if not self.aware:
            return "reproduction"
        return "I0"

    @property
    def sees_deadlines(self):
        return self.method in ("EDF", "SMEC", "EDF-drop", "shed", "MPC")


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
    hol: tuple[int, ...] = ()
    deadline_hol: tuple[bool, ...] = ()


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
    rates: list[float] = field(default_factory=list)
    warm_rates: dict = field(default_factory=dict)

    def __post_init__(self):
        if self.spec.pf_ms <= 0 or self.spec.horizon < self.spec.period or self.spec.period < 1:
            raise ValueError("Invalid PF window or MPC horizon/period")
        if self.spec.weight <= 0 or self.spec.forecast not in ("held", "mean"):
            raise ValueError("Invalid protected weight or forecast")
        if not self.throughput:
            self.throughput = [0.0] * (self.scenario.traffic.competitors + 1)

    def observe(self, served, capacities):
        if self.spec.method in ("PF", "SMEC", "M-LWDF", "RR"):
            step = 1 - exp(-self.scenario.radio.slot_ms / self.spec.pf_ms)
            for u, amount in enumerate(served):
                self.throughput[u] += step * (amount - self.throughput[u])
        if self.spec.forecast == "mean" or self.spec.method != "MPC":
            if any(item[-1] for item in capacities):
                if not self.rates:
                    self.rates = [cap[-1] for cap in capacities]
                else:
                    for u, cap in enumerate(capacities):
                        self.rates[u] += 0.05 * (cap[-1] - self.rates[u])

    def historical_throughput(self, window_ms, grants):
        if window_ms == self.spec.pf_ms:
            return self.throughput.copy()
        if window_ms not in self.warm_rates:
            step = 1 - exp(-self.scenario.radio.slot_ms / window_ms)
            means = [0.0] * len(self.throughput)
            for _, _, _, _, served in grants:
                for u, amount in enumerate(served):
                    means[u] += step * (amount - means[u])
            self.warm_rates[window_ms] = means
        return self.warm_rates[window_ms].copy()

    def drops(self, view):
        if self.spec.method == "shed":
            return self.shed(view)
        if self.spec.method not in ("EDF-drop", "MPC"):
            return ()
        radio = self.scenario.radio
        now = view.t
        drop, future = [], {}
        for u, queue in enumerate(view.pending):
            if u in view.blocked:
                continue
            for _, members in self.jobs(queue).items():
                deadline = min(map(scheduler_deadline, members))
                if deadline < now:
                    drop.extend(p.id for p in members)
                    continue
                if deadline not in future:
                    future[deadline] = sum(radio.capacities(radio.max_mcs, radio.symbols(t))[radio.prbs]
                                           for t in range(now + 1, deadline + 1))
                available = view.capacities[u][radio.prbs] + future[deadline]
                if sum(p.size for p in members) > available + self.spec.drop_margin:
                    drop.extend(p.id for p in members)
        return tuple(drop)

    def jobs(self, queue):
        jobs = {}
        for p in queue:
            if scheduler_deadline(p) is not None:
                jobs.setdefault(score_unit(p, self.scenario.traffic.mode == "xr"), []).append(p)
        return jobs

    def shed(self, view):
        radio = self.scenario.radio
        jobs, drop = [], []
        for u, queue in enumerate(view.pending):
            if u in view.blocked:
                continue
            rho = radio.rho(view.mcs[u], radio.symbols(view.t))
            if not radio.symbols(view.t):
                rho = radio.rho(view.mcs[u], max(radio.symbols(t) for t in range(len(radio.tdd))))
            for members in self.jobs(queue).values():
                deadline = min(map(scheduler_deadline, members))
                if deadline < view.t:
                    drop.extend(p.id for p in members)
                elif rho:
                    cost = sum(p.size for p in members) / rho
                    jobs.append((deadline, cost, tuple(p.id for p in members), self.weight(u)))
                # A temporary CQI outage gives no finite cost estimate.
        queued, used = [], 0
        limit, slot = 0, view.t
        for deadline, cost, ids, weight in sorted(jobs):
            while slot <= deadline:
                if radio.symbols(slot):
                    limit += radio.prbs
                slot += 1
            used += cost
            heappush(queued, (-cost / weight, cost, ids))
            while used > limit + self.spec.drop_margin:
                _, removed, discarded = heappop(queued)
                used -= removed
                drop.extend(discarded)
        return tuple(drop)

    def weight(self, u):
        return self.spec.weight if u == 0 else 1.0

    def pf_score(self, view, u):
        rate = view.capacities[u][-1]
        mean = self.throughput[u]
        return rate / mean ** self.spec.pf_alpha if mean > 0 else float("inf")

    def exp_mean(self, view, eligible):
        delays = [view.hol[u] for u in eligible if not view.deadline_hol or view.deadline_hol[u]]
        return self.scenario.radio.slot_ms * sum(delays) / max(1, len(delays))

    def score(self, view, u, planned, head=None, *, exp_mean=None):
        method, t = self.spec.method, view.t
        size, rate = view.queues[u], view.capacities[u][-1]
        weight = self.weight(u)
        if method == "MW":
            return weight * size * rate
        if method == "PF":
            return weight * self.pf_score(view, u)
        if method in ("M-LWDF", "EXP-rule"):
            s = self.scenario
            tau = (s.traffic.rival_deadline * s.radio.slot_ms
                   if u and s.traffic.rival_deadline is not None else self.spec.qos_ms)
            delay = view.hol[u] * s.radio.slot_ms
            if method == "M-LWDF":
                a = -log(self.spec.qos_violation) / tau
                return weight * a * delay * rate / max(self.throughput[u], 1.0), rate
            if exp_mean is None:
                eligible = [v for v, size in enumerate(view.queues)
                            if size and v not in view.blocked and view.capacities[v][-1] > 0]
                exp_mean = self.exp_mean(view, eligible)
            b = max(self.rates[u], 1) if self.rates else 1
            # Sadiq et al. Eq. (15), in monotonic log form.
            if view.deadline_hol and not view.deadline_hol[u]:
                delay = 0
            return log(weight * rate / b) + (self.spec.exp_factor / tau) * delay / (self.spec.exp_c + sqrt(exp_mean))
        head = view.pending[u][0] if head is None else head
        deadline = scheduler_deadline(head)
        if method == "SMEC":
            if deadline is None:
                return weight * self.pf_score(view, u)
            budget = (deadline - t) * self.scenario.radio.slot_ms
            priority = 1 / ((budget / 1000) ** 2 + 1e-8) if budget >= 0 else 1e8 - budget
            return weight * priority
        slack = deadline - t if deadline is not None else float("inf")
        # Positive slack shrinks with priority; negative slack retains the
        # same age ordering at unit weight.
        urgency = -slack / weight if slack >= 0 else -slack * weight
        return (planned.get(u, 0) * weight, urgency, rate)

    def forecast_arrivals(self, packets, omitted, seed):
        errors = {}
        output = []
        for p in packets:
            if p.ue != 0 or p.kind != "new" or p.id in omitted:
                continue
            if self.spec.plan_error:
                unit = score_unit(p, self.scenario.traffic.mode == "xr")
                if unit not in errors:
                    rng = Random(f"{seed}:{unit}:PLAN")
                    errors[unit] = (round(self.spec.horizon * self.spec.plan_error * rng.uniform(-1, 1)),
                                    1 + self.spec.plan_error * rng.uniform(-1, 1))
                shift, scale = errors[unit]
                p = replace(p, size=max(1, round(scale * p.size)),
                                                     arrival=max(p.release, p.arrival + shift))
            output.append(p)
        return tuple(output)

    def update_plan(self, view, announced):
        t = view.t
        if t < self.next_plan:
            return
        end = min(self.scenario.stop, t + self.spec.horizon)
        self.next_plan = t + self.spec.period
        pending = [replace(p, logical=p.id, deadline=scheduler_deadline(p)) for u, queue in enumerate(view.pending)
                   if u not in view.blocked for p in queue if scheduler_deadline(p) is not None]
        pending.extend(replace(p, logical=p.id, deadline=scheduler_deadline(p))
                       for p in announced if t < p.arrival < end)
        if len({p.ue for p in pending}) < 2:
            # At most one deadline UE is represented in the forecast.
            # Work-conserving deadline fallback covers its currently queued demand.
            self.plan = {}
            return
        radio = self.scenario.radio
        forecast = view.mcs
        if self.spec.forecast == "mean" and self.rates:
            symbols = max(radio.symbols(slot) for slot in range(len(radio.tdd)))
            forecast = tuple(min(range(-1, radio.max_mcs + 1),
                                 key=lambda m: abs(radio.capacities(m, symbols)[-1] - target))
                             for target in self.rates)
        channel = dict.fromkeys(range(t, end), forecast)
        channel[t] = view.mcs
        frames = self.scenario.traffic.mode == "xr"
        weights = {score_unit(p, frames): self.spec.weight for p in pending if p.ue == 0}
        result = solve(pending, radio, channel, t, end, want_plan=True, frames=frames,
                       weights=weights, max_edges=MPC_MILP_MAX_EDGES)
        self.plan = result.plan_units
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
        exp_mean = self.exp_mean(view, active) if self.spec.method == "EXP-rule" else None
        order = sorted(active, key=lambda u: (u - self.cursor) % len(view.queues))
        groups = list(view.available)
        if self.spec.method == "RR" and not self.spec.aware:
            self.equal_split(view, order, groups, grants, prbs)
        else:
            planned = self.plan.get(view.t, {})
            positions = [0] * len(prbs)
            ends = [view.pending[u][0].size if view.pending[u] else 0 for u in range(len(prbs))]
            served_by_unit = {}
            priorities = {}

            def update(u):
                if not self.spec.sees_deadlines:
                    priorities[u] = self.score(view, u, {}, exp_mean=exp_mean)
                    return
                queue = view.pending[u]
                before = view.capacities[u][prbs[u]]
                while positions[u] + 1 < len(queue) and before >= ends[u]:
                    positions[u] += 1
                    ends[u] += queue[positions[u]].size
                head = queue[positions[u]]
                remaining = {}
                if self.spec.method == "MPC":
                    unit = score_unit(replace(head, logical=head.id), self.scenario.traffic.mode == "xr")
                    used = max(0, before - (ends[u] - head.size))
                    remaining[u] = max(0, planned.get(unit, 0) - served_by_unit.get(unit, 0) - used)
                priorities[u] = self.score(view, u, remaining, head)
                return head

            if self.spec.method != "RR":
                for u in order:
                    update(u)
            for group in groups:
                eligible = [u for u in order if view.queues[u] > view.capacities[u][prbs[u]]]
                if not eligible:
                    break
                if self.spec.method == "RR":
                    u = min(eligible, key=lambda ue: prbs[ue] / self.weight(ue)) if self.spec.weight != 1 else eligible[0]
                    order = [item for item in order if item != u] + [u]
                else:
                    u = max(eligible, key=priorities.__getitem__)
                grants[group] = u
                before = view.capacities[u][prbs[u]]
                prbs[u] += view.groups[group]
                after = view.capacities[u][prbs[u]]
                if self.spec.sees_deadlines and after < view.queues[u]:
                    if self.spec.method == "MPC":
                        queue = view.pending[u]
                        j, end = positions[u], ends[u]
                        while j < len(queue) and end <= after:
                            head = queue[j]
                            unit = score_unit(replace(head, logical=head.id), self.scenario.traffic.mode == "xr")
                            served_by_unit[unit] = served_by_unit.get(unit, 0) + head.size
                            j += 1
                            if j < len(queue):
                                end += queue[j].size
                    if self.spec.method == "MPC" or before < ends[u] <= after:
                        update(u)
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
        if (mode is None or self.scenario.traffic.generator == "none"
                or (mode in ("expiry", "receiver") and signal is None)):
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
        floors = {u: (view.queues[u] if self.spec.loan_floor is None else
                      self.spec.loan_floor * min(view.queues[u], view.capacities[u][prbs[u]])) for u in grants.values()}
        for group, donor in list(grants.items()):
            if borrowed == limit or view.queues[0] <= view.capacities[0][prbs[0]]:
                break
            n = view.groups[group]
            if donor == 0 or n != full_size:
                continue
            donor_prbs = prbs[donor] - n
            if self.spec.spare_protected:
                donor_prbs -= donor_prbs % full_size
            if donor_prbs < full_size or view.capacities[donor][donor_prbs] < floors[donor] + reserve:
                continue
            grants[group] = 0
            prbs[0] += n
            prbs[donor] -= n
            borrowed += 1
        return borrowed

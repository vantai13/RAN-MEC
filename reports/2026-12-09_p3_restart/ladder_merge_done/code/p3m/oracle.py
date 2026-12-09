"""HiGHS count and epsilon-constraint upper bounds with logical/PDU-set rewards."""

from collections import defaultdict
from dataclasses import dataclass, field
from math import floor, inf
from warnings import catch_warnings, filterwarnings

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, OptimizeWarning, linprog, milp
from scipy.sparse import coo_matrix, csr_matrix, vstack

from .config import MILP_MAX_EDGES, MILP_NODES
from .traffic import score_unit

HIGHS_THREADS = 1


def highs(solver, *args, options=None, **kwargs):
    # SciPy forwards native HiGHS options after issuing this specific warning.
    with catch_warnings():
        for category in (RuntimeWarning, OptimizeWarning):
            filterwarnings("ignore", message=r"Unrecognized options detected: .*\bthreads\b", category=category)
        return solver(*args, options={**(options or {}), "threads": HIGHS_THREADS}, **kwargs)


@dataclass(frozen=True)
class OracleResult:
    bound: float | None
    mode: str
    plan: dict
    packets: int
    edges: int
    objective: float | None = None
    plan_units: dict = field(default_factory=dict)
    met_units: tuple | None = None


class Oracle:
    def __init__(self, packets, radio, trace, t0, t1, *, frames=False, required=None,
                 exact_solo=False, rho_override=None, window_only=True):
        if exact_solo and len(trace[t0]) != 1:
            raise ValueError("Exact solo capacity requires one UE")
        slots = t1 - t0
        copies = defaultdict(list)
        for p in packets:
            if p.deadline is not None and (not window_only or p.deadline < t1):
                copies[score_unit(p, frames), p.logical].append(p)
        if required is None:
            required = defaultdict(set)
            for unit, logical in copies:
                required[unit].add(logical)
        efficiencies = {}
        rows, cols, values, edges = [], [], [], []
        self.units = []
        self.protected = []
        demand_row = slots
        row_units = {}
        reservoir = defaultdict(list)
        for (unit, logical), options in copies.items():
            reservoir[unit].append((logical, options))

        for unit, members in required.items():
            available = reservoir[unit]
            if len(available) != len(members):
                continue
            demand = defaultdict(int)
            for _, options in available:
                # Gain an optimistic upper bound for duplication by allowing the
                # smallest residual of any copy at the earliest available time.
                p = options[0]
                key = p.ue, max(t0, min(q.arrival for q in options)), max(q.deadline for q in options)
                demand[key] += min(q.size for q in options)
            feasible = []
            for (ue, arrival, deadline), size in demand.items():
                options = []
                for t in range(arrival, min(deadline + 1, t1)):
                    key = t, ue
                    if key not in efficiencies:
                        symbols = radio.symbols(t)
                        mcs = trace[t][ue]
                        if rho_override is not None:
                            rate = rho_override[t][ue]
                        elif exact_solo:
                            rate = radio.capacities(mcs, symbols)[radio.prbs] / radio.prbs
                        else:
                            rate = radio.rho(mcs, symbols)
                        efficiencies[key] = rate
                    capacity = efficiencies[key] * radio.prbs
                    if capacity:
                        options.append((t, capacity))
                if sum(cap for _, cap in options) + 1e-7 < size:
                    feasible = []
                    break
                feasible.append((ue, size, options))
            if not feasible:
                continue
            index = len(self.units)
            self.units.append(unit)
            self.protected.append(available[0][1][0].ue == 0)
            for ue, size, options in feasible:
                row_units[demand_row] = unit
                rows.append(demand_row)
                cols.append(index)
                values.append(1.0)
                for t, capacity in options:
                    edges.append((t, ue, size, demand_row, size / capacity))
                demand_row += 1

        n = len(self.units)
        for column, (t, _, _, row, occupancy) in enumerate(edges, n):
            rows.extend((t - t0, row))
            cols.extend((column, column))
            values.extend((occupancy, -1.0))
        self.edges = edges
        self.row_units = row_units
        self.matrix = coo_matrix((values, (rows, cols)), shape=(demand_row, n + len(edges))).tocsc()
        self.upper = np.r_[np.ones(slots), np.zeros(demand_row - slots)]
        self.protected = np.array(self.protected, dtype=bool)

    def solve(self, *, competitor_min=None, weights=None, relaxation=False, want_plan=False, want_met=False,
              node_limit=MILP_NODES, max_edges=MILP_MAX_EDGES, time_limit=None):
        n, e = len(self.units), len(self.edges)
        floor_count = max(0, competitor_min or 0)
        if floor_count > np.count_nonzero(~self.protected):
            return OracleResult(None, "infeasible", {}, n, e)
        if not n:
            return OracleResult(0, "MILP", {}, n, e, 0, met_units=() if want_met else None)
        matrix, upper = self.matrix, self.upper
        if floor_count:
            indices = np.flatnonzero(~self.protected)
            row = csr_matrix((-np.ones(len(indices)), (np.zeros(len(indices)), indices)), shape=(1, n + e))
            matrix = vstack((matrix, row), format="csc")
            upper = np.r_[upper, -floor_count]
        objective = np.zeros(n + e)
        objective[:n] = -(
            self.protected.astype(float) if competitor_min is not None else
            np.array([weights.get(unit, 1.0) for unit in self.units]) if weights else 1.0
        )

        if not relaxation and e <= max_edges:
            options = {"node_limit": node_limit, "mip_rel_gap": 0.0}
            if time_limit is not None:
                options["time_limit"] = time_limit
            result = highs(milp, objective, integrality=np.r_[np.ones(n, dtype=np.uint8), np.zeros(e, dtype=np.uint8)],
                           bounds=Bounds(0, 1), constraints=LinearConstraint(matrix, -inf, upper), options=options)
            if result.status == 0:
                return self.finish(result, "MILP", -result.fun, want_plan, want_met)
            if result.status == 2:
                return OracleResult(None, "infeasible", {}, n, e)
            # SciPy 1.18 maps HiGHS's internal solution-limit status to 4
            # instead of time/iteration limit (1). Neither proves optimality.
            limit = result.status == 1 or (result.status == 4 and "Solution limit reached" in result.message)
            if not limit:
                raise RuntimeError(f"HiGHS MILP failed: {result.message}")
            if want_plan and result.x is not None and -result.fun > 0:
                dual = getattr(result, "mip_dual_bound", None)
                return self.finish(result, "MPC-incumbent", n if dual is None else -dual, True)
        result = highs(linprog, objective, A_ub=matrix, b_ub=upper, bounds=(0, 1), method="highs")
        if result.status == 2:
            return OracleResult(None, "infeasible", {}, n, e)
        if not result.success:
            raise RuntimeError(f"HiGHS LP failed: {result.message}")
        value = -result.fun
        return self.finish(result, "LP", value if weights else floor(value + 1e-6), want_plan)

    def finish(self, result, mode, bound, want_plan, want_met=False):
        plan = defaultdict(lambda: defaultdict(float))
        plan_units = defaultdict(lambda: defaultdict(float))
        n = len(self.units)
        if want_plan:
            for fraction, (t, ue, size, row, _) in zip(result.x[n:], self.edges, strict=True):
                if fraction > 1e-7:
                    plan[t][ue] += fraction * size
                    plan_units[t][self.row_units[row]] += fraction * size
        met_units = tuple(unit for unit, met in zip(self.units, result.x[:n], strict=True) if met > 0.5) if want_met else None
        return OracleResult(bound, mode, {t: dict(row) for t, row in plan.items()},
                            n, len(self.edges), -result.fun,
                            {t: dict(row) for t, row in plan_units.items()}, met_units)


def solve(packets, radio, trace, t0, t1, *, frames=False, required=None,
          exact_solo=False, rho_override=None, window_only=None, **kwargs):
    if window_only is None:
        window_only = not kwargs.get("want_plan", False)
    return Oracle(packets, radio, trace, t0, t1, frames=frames, required=required,
                  exact_solo=exact_solo, rho_override=rho_override,
                  window_only=window_only).solve(**kwargs)

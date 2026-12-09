"""HiGHS oracle upper bound, eliminating p via p = sum(y) / rho."""

from collections import defaultdict
from dataclasses import dataclass
from math import floor

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import coo_matrix

from .config import MILP_MAX_EDGES, MILP_NODES


@dataclass(frozen=True)
class OracleResult:
    bound: float
    mode: str
    plan: dict
    packets: int
    edges: int
    objective: float | None = None


def solve(packets, radio, trace, t0, t1, *, weights=None, relaxation=False,
          want_plan=False, node_limit=MILP_NODES, max_edges=MILP_MAX_EDGES):
    """Maximize met logical deadline packets. The plan may reorder FIFO.

    y is expressed as a fraction of a packet to keep coefficient scales small.
    The resource coefficient size / (rho * PRBs) then measures slot occupancy.
    """
    weights = weights if weights is not None else {}
    candidates, edges = [], []
    logical_rows = defaultdict(list)
    efficiencies = {}
    for p in packets:
        if p.deadline is None:
            continue
        interval = []
        for t in range(max(t0, p.arrival), min(t1, p.deadline + 1)):
            key = t, p.ue
            if key not in efficiencies:
                efficiencies[key] = radio.rho(trace[t][p.ue], radio.symbols(t))
            rho = efficiencies[key]
            if rho:
                interval.append((t, rho))
        if interval and sum(rho * radio.prbs for _, rho in interval) + 1e-9 >= p.size:
            index = len(candidates)
            candidates.append(p)
            logical_rows[p.logical].append(index)
            edges.extend((index, t, rho) for t, rho in interval)
    count = len(candidates)
    if not count:
        return OracleResult(0, "MILP", {}, 0, 0, 0)
    slots = t1 - t0
    groups = [indices for indices in logical_rows.values() if len(indices) > 1]
    objective = np.zeros(count + len(edges))
    objective[:count] = [-weights.get(p.logical, 1.0) for p in candidates]
    rows = list(range(count))
    cols = list(range(count))
    vals = [1.0] * count
    for e, (index, t, rho) in enumerate(edges, count):
        rows.extend((index, count + t - t0))
        cols.extend((e, e))
        vals.extend((-1.0, candidates[index].size / (rho * radio.prbs)))
    for row, indices in enumerate(groups, count + slots):
        rows.extend([row] * len(indices))
        cols.extend(indices)
        vals.extend([1.0] * len(indices))
    size = count + slots + len(groups)
    matrix = coo_matrix((vals, (rows, cols)), shape=(size, len(objective))).tocsc()
    upper = np.r_[np.zeros(count), np.ones(slots + len(groups))]
    # Full completion in the real simulator is also a solution here. When HiGHS
    # times out, report an optimal LP upper bound and optionally keep its incumbent plan.
    if not relaxation and len(edges) <= max_edges:
        integrality = np.r_[np.ones(count, dtype=np.uint8), np.zeros(len(edges), dtype=np.uint8)]
        result = milp(objective, integrality=integrality, bounds=Bounds(0, 1),
                      constraints=LinearConstraint(matrix, -np.inf, upper),
                      options={"node_limit": node_limit, "mip_rel_gap": 0.0})
        if result.status == 0:
            return finish(result, "MILP", -result.fun, candidates, edges, want_plan)
        if result.status != 1:
            raise RuntimeError(f"HiGHS MILP failed: {result.message}")
        if want_plan and result.x is not None and -result.fun > 0:
            # MPC uses the feasible incumbent when interrupted. The external oracle
            # never uses the incumbent as an upper bound.
            dual = getattr(result, "mip_dual_bound", None)
            bound = float(len(logical_rows)) if dual is None or not np.isfinite(dual) else -dual
            return finish(result, "MPC-incumbent", bound, candidates, edges, True)
    result = linprog(objective, A_ub=matrix, b_ub=upper, bounds=(0, 1), method="highs")
    if not result.success:
        raise RuntimeError(f"HiGHS LP failed: {result.message}")
    value = -result.fun
    bound = floor(value + 1e-6) if not weights else value
    return finish(result, "LP", bound, candidates, edges, want_plan)


def finish(result, mode, bound, packets, edges, want_plan):
    plan = defaultdict(lambda: defaultdict(float))
    if want_plan:
        for fraction, (index, t, _) in zip(result.x[len(packets):], edges, strict=True):
            if fraction > 1e-7:
                p = packets[index]
                plan[t][p.ue] += fraction * p.size
    return OracleResult(bound, mode, {t: dict(row) for t, row in plan.items()},
                        len(packets), len(edges), -result.fun)

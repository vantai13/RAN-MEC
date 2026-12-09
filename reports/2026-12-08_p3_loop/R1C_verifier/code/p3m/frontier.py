"""Evaluate count frontiers against the observed competitor counts."""

from .oracle import Oracle


def evaluate(episode, rows, *, incumbent, warm, grid=True):
    s = episode.scenario
    packets, required, (p_done, c_done), rates = episode.oracle_data(incumbent=incumbent, warm=warm)
    problem = Oracle(packets, s.radio, episode.trace, s.t0, s.stop,
                     frames=s.traffic.mode == "xr", required=required, rho_override=rates)
    p_total, c_total = rows[0]["protected_offered"], rows[0]["competitor_offered"]
    assert all((r["protected_offered"], r["competitor_offered"]) == (p_total, c_total) for r in rows)
    witnesses = {(r["protected_met"], r["competitor_met"]) for r in rows}
    floors = {c for _, c in witnesses}
    if grid:
        floors.update((c_total * i + 3) // 4 for i in range(5))
    solve_options = (dict(node_limit=4, max_edges=12000) if s.traffic.mode == "old" else
                     dict(node_limit=48, max_edges=60000))
    if (p_total, c_total) in witnesses:
        total, total_mode = p_total + c_total, "witness-optimal"
    else:
        answer = problem.solve(**solve_options)
        total, total_mode = answer.bound + p_done + c_done, answer.mode

    frontier = {}
    for floor in sorted(floors):
        if any(p == p_total and c >= floor for p, c in witnesses):
            frontier[floor] = {"protected_bound": p_total, "mode": "witness-optimal"}
            continue
        answer = problem.solve(competitor_min=floor - c_done, **solve_options)
        frontier[floor] = {"protected_bound": None if answer.bound is None else p_done + answer.bound,
                           "mode": answer.mode}
    for row in rows:
        point = frontier[row["competitor_met"]]
        bound = point["protected_bound"]
        assert bound is not None and row["protected_met"] <= bound, (row, point)
        assert row["cell_met"] <= total, (row, total)
        row.update(oracle_met=total, oracle_mode=total_mode, oracle_edges=len(problem.edges),
                   oracle_protected_at_own_competitor=bound, oracle_frontier_mode=point["mode"],
                   oracle_violation=0)
    return frontier, rates

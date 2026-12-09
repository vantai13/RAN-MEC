"""Matched source checks and diagnostics for R1B."""

from itertools import product
from math import inf

from screen import frame_inventory, rival_packets


def verify_inputs(control, cutover):
    """Hold exogenous inputs fixed, preserving M10's intentional G5 resize."""
    assert control.seed == cutover.seed and control.trace == cutover.trace
    assert control.units.keys() == cutover.units.keys()
    assert control.frame_deadlines() == cutover.frame_deadlines()
    assert rival_packets(control) == rival_packets(cutover)
    a, b = map(frame_inventory, (control, cutover))
    assert a.keys() == b.keys()
    resized = [key for key in a if a[key] != b[key]]
    t = cutover.scenario.traffic
    first_new = next((key for key in a if key[0] == 0 and key[2] >= t.cutover), None)
    assert resized == ([first_new] if t.generator == "G5" and first_new is not None else [])
    if resized:
        assert sum(b[first_new]) == round(sum(a[first_new]) * t.intra_ratio)


def metrics_by_slot(episode, run):
    """Record payload service in radio slots, including partial BE PDUs."""
    n = episode.scenario.stop
    best_effort = [0] * n
    dead_ingress = [0] * n
    late_at_tx = [0] * n
    dead_prbs = [0.0] * n
    late_prbs = [0.0] * n
    for t, action, pdu, size in run.events:
        if action != "serve":
            continue
        packet = episode.packets[pdu]
        if packet.kind == "background":
            best_effort[t] += size
        elif not packet.ue and packet.ingress is not None and t > packet.deadline:
            _, prbs, capacity, _, _ = run.grants[t]
            air = size * prbs[0] / capacity[0]
            late_at_tx[t] += size
            late_prbs[t] += air
            if packet.ingress > packet.deadline:
                dead_ingress[t] += size
                dead_prbs[t] += air
    return dict(be_bytes=best_effort, dead_bytes=dead_ingress, late_bytes=late_at_tx,
                dead_prb_equiv=dead_prbs, late_prb_equiv=late_prbs)


def reordering(episode, run, lo, hi):
    cut = episode.scenario.traffic.cutover
    new, old = [], []
    for (ue, _), members in episode.units.items():
        p = next(iter(members.values()))[0]
        if ue or p.ingress is None or not lo <= p.release <= hi:
            continue
        completion = max(min(run.completed.get(copy.id, inf) for copy in copies)
                         for copies in members.values())
        (new if p.release >= cut else old).append((p.ingress, completion))
    comparisons = list(product(old, new))
    return dict(reorder_eligible=len(comparisons),
                reorder_ingress=sum(a[0] > b[0] for a, b in comparisons),
                reorder_delivery_eligible=sum(a[1] < inf and b[1] < inf for a, b in comparisons),
                reorder_delivery=sum(b[1] < a[1] < inf for a, b in comparisons))


def attribution(reference, method, lo, hi, app_budget, cn):
    """Classify frame changes by the baseline ingress, with shared frame IDs."""
    classes = ("never_ingressed", "dead", "urgent", "fresh")
    counts = {f"{kind}_{counter}": 0 for kind in classes for counter in ("n", "rescued", "harmed")}
    for key, (release, baseline_met, _, _, remaining) in reference.items():
        if not key[0] and lo <= release <= hi:
            if remaining is None:
                label = "never_ingressed"
            elif remaining <= 0:
                label = "dead"
            elif remaining < app_budget - cn:
                label = "urgent"
            else:
                label = "fresh"
            method_met = method[key][1]
            counts[f"{label}_n"] += 1
            counts[f"{label}_rescued"] += method_met and not baseline_met
            counts[f"{label}_harmed"] += baseline_met and not method_met
    return counts

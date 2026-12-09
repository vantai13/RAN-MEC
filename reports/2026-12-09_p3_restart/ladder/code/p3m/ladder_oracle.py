"""Certified search for copy-based handover and commit plans on the slot grid."""

import numpy as np

from p3m.coupling import interval_bytes
from p3m.ladder import COPY_ORACLE, L5_OPTIONS, OPTIONS, copy_plan, hint_at, round_overhead
from p3m.ladder_link import optimistic_arrivals
from p3m.mobility import SLOT_MS
from p3m.migration import slots

# Measure the menu first, then spend a bounded number of additional slot replays
# closing its certificate. The bound always covers the entire slot grid.
COARSE_HOLD_MS = 40
COARSE_COMMIT_MS = 5
COARSE_REPLAYS = 24
GRID_REPLAYS = 48


def latest_ingress(evaluation, radio):
    """Invert solo service over source, first target segment and target recovery."""
    ep = evaluation.ep
    ho, resume, _, out, back = radio
    source, target = evaluation.prefix
    deadlines = evaluation.deadline_end
    target_end = np.minimum(out, deadlines)
    later = interval_bytes(target, np.full_like(deadlines, back), deadlines)
    earlier = interval_bytes(target, np.full_like(deadlines, resume), target_end)
    latest_after = np.searchsorted(target, target[deadlines] - ep.sizes, side="right") - 1
    latest_before = np.searchsorted(target, target[target_end] - (ep.sizes - later), side="right") - 1
    latest_source = np.searchsorted(source, source[np.minimum(ho, deadlines)] -
                                    (ep.sizes - later - earlier), side="right") - 1
    return np.where(later >= ep.sizes, latest_after,
                    np.where(later + earlier >= ep.sizes, latest_before, latest_source))


def commit_ingress(ep, start):
    """Earliest arrivals for all commits before inter-edge serialization."""
    commits = np.arange(start, ep.maximum_commit + 1)
    residual = np.asarray(ep.copy(start, round_overhead(ep))[0].residual)
    length = np.ceil((ep.model.overhead_ms + residual / ep.model.mb_ms) / SLOT_MS - 1e-9).astype(int)
    departures = np.stack([ep.edge_departures(int(commit), int(commit + gap))
                           for commit, gap in zip(commits, length, strict=True)])
    target = ep.releases >= commits[:, None]
    base = departures + np.where(target, ep.traffic.path_b, ep.traffic.path_a)
    return commits, departures, target, base


def slot_bounds(evaluation, hold_step=1):
    """Cover every realized radio timeline and every admissible commit slot."""
    ep = evaluation.ep
    radios = {}
    for requested in range(ep.anchor, ep.limit + 1, hold_step):
        radio = ep.radio_interval(requested)
        # The same realized radio timeline after RLF has the same hint and plans.
        radios.setdefault(radio, requested)

    horizon = ep.maximum_commit + 1
    earliest = min(ep.anchor, *(hint_at(ep, radio[0]) for radio in radios))
    bounds = np.full((len(radios), horizon - earliest, len(ep.windows)), -1, dtype=np.int16)
    menu = np.zeros(bounds.shape[:2], dtype=bool)
    starts = []
    last_start = None
    for i, (radio, requested) in enumerate(radios.items()):
        ho = radio[0]
        start = min(ep.anchor, hint_at(ep, ho))
        starts.append(start)
        if start != last_start:
            commits, departures, target, base = commit_ingress(ep, start)
            last_start = start
        remote = ((departures >= ho) != target) & (departures < ep.stop)
        cross = slots(ep.cell.cross, SLOT_MS)
        if evaluation.link_mode == "legacy" or evaluation.legacy_link_route:
            arrival = base + remote * cross
        else:
            arrival = optimistic_arrivals(departures, base, remote, ho, cross)
        possible = arrival <= latest_ingress(evaluation, radio)
        for w, window in enumerate(ep.windows):
            bounds[i, start - earliest:, w] = np.count_nonzero(possible[:, window], axis=1)
        if (requested - ep.anchor) % slots(COARSE_HOLD_MS, SLOT_MS) == 0:
            coarse = ((commits - ho) % slots(COARSE_COMMIT_MS, SLOT_MS)) == 0
            coarse[[0, -1]] = True
            menu[i, start - earliest:] = coarse
    return tuple(radios.values()), starts, earliest, bounds, menu


def choose_oracle(evaluation, options, grid_replays=GRID_REPLAYS, hold_step=1):
    """Maximize protected frames, reporting a valid bound if the search stops early."""
    if options.keys() != set(OPTIONS):
        raise ValueError("Copy-based oracle requires every arm/knob plan")
    ep = evaluation.ep
    outcomes = {key: evaluation.score(plan) for key, plan in options.items()}
    winners = []
    for w in range(len(ep.windows)):
        key = max(outcomes, key=lambda key: (outcomes[key][w].met, outcomes[key][w].rival_met))
        winners.append((key, options[key], outcomes[key][w].met))
    initial = [best[2] for best in winners]
    requested, starts, earliest, bound, menu = slot_bounds(evaluation, hold_step)
    valid = bound[:, :, 0] >= 0
    examined = np.zeros(bound.shape[:2], dtype=bool)
    scored = 0

    def search(subset, budget):
        nonlocal scored
        improvement = (bound - [best[2] for best in winners]).max(axis=-1)
        order = np.flatnonzero(subset & ~examined & (improvement > 0))
        order = order[np.argsort(-improvement.ravel()[order], kind="stable")]
        before = evaluation.eval_count
        for idx in order:
            h, c = np.unravel_index(idx, examined.shape)
            if not any(limit > best[2] for limit, best in zip(bound[h, c], winners, strict=True)):
                continue
            if budget is not None and evaluation.eval_count - before >= budget:
                break
            commit = earliest + int(c)
            plan = copy_plan(ep, requested[h], starts[h], commit, "copy-based oracle hold/commit",
                             hint=hint_at(ep, ep.radio_interval(requested[h])[0]))
            score = evaluation.score(plan)
            examined[h, c] = True
            scored += 1
            for w, outcome in enumerate(score):
                if outcome.met > bound[h, c, w]:
                    raise AssertionError(("oracle solo bound violated", ep.seed, plan, outcome, bound[h, c]))
                if outcome.met > winners[w][2]:
                    knobs = ((requested[h] - ep.anchor) * SLOT_MS, (commit - plan.ho) * SLOT_MS)
                    winners[w] = ((f"{COPY_ORACLE} menu", knobs), plan, outcome.met)

    search(menu, COARSE_REPLAYS)
    search(valid, grid_replays)
    incumbent = np.array([best[2] for best in winners])
    remaining = valid & ~examined
    upper = np.maximum(incumbent, bound[remaining].max(axis=0, initial=-1))
    unresolved = int(np.count_nonzero(remaining & np.any(bound > incumbent, axis=-1)))
    return winners, dict(actions=int(valid.sum()), menu=int(menu.sum()), scored=scored,
                         pruned=int(valid.sum()) - scored - unresolved, unresolved=unresolved,
                         upper_bound=upper.tolist(), exact=(upper == incumbent).tolist(),
                         comparisons=len(options) * len(winners),
                         minimum_margin=min(int(a) - b for a, b in zip(incumbent, initial, strict=True)))


def extend_oracle(evaluation, copy_winners, copy_certificate, l5_plans):
    """Certify the union of the original action set and the exhaustively scored L5 grid."""
    if l5_plans.keys() != set(L5_OPTIONS):
        raise ValueError("Extended oracle requires every L5 plan")
    outcomes = {key: evaluation.score(plan) for key, plan in l5_plans.items()}
    winners, upper, exact, margins = [], [], [], []
    for w, (copy_pick, copy_bound) in enumerate(zip(copy_winners, copy_certificate["upper_bound"], strict=True)):
        key = max(outcomes, key=lambda key: (outcomes[key][w].met, outcomes[key][w].rival_met))
        best_l5 = outcomes[key][w].met
        pick = (key, l5_plans[key], best_l5) if best_l5 > copy_pick[2] else copy_pick
        bound = max(copy_bound, best_l5)
        if not max(copy_pick[2], best_l5) <= pick[2] <= bound <= outcomes[key][w].offered:
            raise AssertionError(("Extended oracle dominance or certificate failed", evaluation.ep.seed, w))
        winners.append(pick)
        upper.append(bound)
        exact.append(pick[2] == bound)
        margins.append(pick[2] - best_l5)
    return winners, dict(upper_bound=upper, exact=exact, comparisons=len(outcomes) * len(winners),
                         minimum_l5_margin=min(margins))

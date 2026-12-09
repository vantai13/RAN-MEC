"""Run paired R2B training, in-seed hindsight and held-out comparisons."""

import argparse
import csv
import hashlib
import json
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from itertools import islice
from pathlib import Path
from statistics import mean
from time import perf_counter, process_time

from p3m.dualexec import SeedRun, WEIGHTS, WINDOWS
from p3m.config import WORKSPACE
from p3m.migration import slots
from runs.r2b_config import (BUDGETS, EXPLORE, TRAIN, core_cells, full_cells, hold_cells,
                             options, pilot_cells, replay_cells, reviewer_cells, scenario)

FIXED = ("B3", "B3h", "B3t")
BASE = ("B1", *FIXED)
METHODS = ("M1", "M2", "M2q", "M2e")
FAMILIES = (*BASE, *METHODS)
MAX_MARKER_MS = 20
RESOURCE_FIELDS = ("overlap", "output_overlap", "dup_air_bytes", "dup_gnb_bytes")
SCORE_FIELDS = ("met", "offered", "rival_met", "rival_offered", "be_bytes", "be_offered_bytes")


def cell_id(cell):
    return hashlib.sha256(cell.name.encode()).hexdigest()[:16]


def score_rows(item, weight, family, params, split, budgets):
    plan = item.action(family, params)
    score = item.evaluate(plan, weight)
    return {w: row_for(item, weight, family, params, split, plan, score[w], w, budgets)
            for w in WINDOWS}


def row_for(item, weight, family, params, split, plan, score, w, budgets):
    cohort = item.control_score(weight)[w]
    overlap = plan.overlap * item.slot if plan else 0
    output_overlap = max(0, plan.cut - plan.ready) * item.slot if plan and plan.overlap else 0
    return dict(cell=cell_id(item.cell), seed=item.seed, split=split, family=family,
                knobs=json.dumps(params, separators=(",", ":")), budget_membership="|".join(map(str, budgets)),
                w=w, weight=weight, t_obs_ms=item.cell.change_bound + w, attainable=int(item.attainable),
                solo_capacity_B_slot=item.solo_capacity, minimum_xr_load=item.minimum_load,
                realized_pre_cutover_load=item.realized_load, control_met=cohort["met"],
                control_rival_met=cohort["rival_met"], control_be_bytes=cohort["be_bytes"],
                loss=cohort["met"] - score["met"], **score,
                overlap=overlap, output_overlap=output_overlap,
                trigger_slot=item.anchor, cut_slot=plan.cut if plan else item.anchor,
                ready_slot=plan.ready if plan else item.anchor, snapshot_slot=item.prepared,
                replay_ms=item.replay_ms, buffered_inputs=item.buffered,
                break_ms=(plan.downtime * item.slot if plan else 0),
                hold_rule=plan.hold if plan else "", hold_slots=plan.hold_slots if plan else 0,
                copy_rule=plan.copy_rule if plan else "", early_terminal=int(plan.early_terminal) if plan else 0)


def memberships(cell, families):
    mapping = defaultdict(list)
    for budget in BUDGETS:
        for family in families:
            for params in options(cell, family, budget):
                if budget not in mapping[family, params]:
                    mapping[family, params].append(budget)
    return mapping


def choose_weight(items):
    # Shared choice maximizes protected met under a 1 pp loss of the rival
    # rate from the unit-weight incumbent, then favors rival met on ties.
    eligible = tuple(item for item in items if item.attainable) or items
    rows = {weight: [item.control_score(weight)[200] for item in eligible] for weight in WEIGHTS}
    floor = sum(row["rival_met"] - .01 * row["rival_offered"] for row in rows[1])
    return max((w for w in WEIGHTS if sum(row["rival_met"] for row in rows[w]) >= floor),
               key=lambda w: (sum(row["met"] for row in rows[w]),
                              sum(row["rival_met"] for row in rows[w]), -abs(w - 1)))


def avg(rows):
    evaluable = tuple(row for row in rows if row["attainable"]) or tuple(rows)
    return {key: mean(row[key] for row in evaluable) for key in (*SCORE_FIELDS, *RESOURCE_FIELDS, "loss")}


def rank(point):
    return (point["met"], point["rival_met"], point["be_bytes"], -point["overlap"],
            -point["dup_air_bytes"], -point["dup_gnb_bytes"])


def combine(a, b, fraction):
    return {key: (1 - fraction) * value + fraction * b[key] for key, value in a.items()}


def matched_baseline(points, target):
    """Best expected fixed-policy mix under a train-panel mean overlap ceiling."""
    lower = [(action, point) for action, point in points.items() if point["overlap"] <= target + 1e-10]
    best = max(lower, key=lambda kv: rank(kv[1]))
    choice = (best[0], best[0], 0.0)
    score = best[1]
    for (a, x) in lower:
        if x["overlap"] >= target - 1e-10:
            continue
        for b, y in points.items():
            if y["overlap"] <= target + 1e-10:
                continue
            alpha = (target - x["overlap"]) / (y["overlap"] - x["overlap"])
            interpolated = combine(x, y, alpha)
            if rank(interpolated) > rank(score):
                choice, score = (a, b, alpha), interpolated
    return choice


def select(cell, training, families):
    decisions = []
    for w in WINDOWS:
        means = {action: avg([row for row in rows if row["w"] == w])
                 for action, rows in training.items()}
        for budget in BUDGETS:
            chosen = {family: max(((family, p) for p in options(cell, family, budget)),
                                   key=lambda action: rank(means[action])) for family in families}
            fixed_points = {action: means[action] for action in means if action[0] in FIXED
                            and action[1] in options(cell, action[0], budget)}
            base_points = {**fixed_points, **{action: means[action] for action in means if action[0] == "B1"}}
            fixed = max(fixed_points, key=lambda action: rank(fixed_points[action]))
            strongest = max(base_points, key=lambda action: rank(base_points[action]))
            decisions.append((w, budget, "premise", fixed, (fixed, fixed, 0.0), strongest))
            for family in families:
                if family in METHODS:
                    method = chosen[family]
                    reference = matched_baseline(base_points, means[method]["overlap"])
                    decisions.append((w, budget, family, method, reference, strongest))
                    if family == "M1":
                        fixed_reference = matched_baseline(fixed_points, means[method]["overlap"])
                        decisions.append((w, budget, "M1_vs_fixed", method, fixed_reference, strongest))
    return decisions


def oracle(item, weight, all_plans):
    """Search one global epoch release per seed and budget, plus causal fence.

    Every distinct takeover boundary is represented at its minimum possible
    cost. Fixed controls, all online actions and their eligible costs are
    included independently as witnesses. Pruning uses actual full-band solo
    TBS, solely offline, and preserves every possible improvement in met count.
    """
    max_cap = slots(max(BUDGETS), item.slot)
    first = min(item.limit, item.prepared)
    last = min(item.limit, first + max_cap)
    cuts = {first, last}
    cuts.update(f.release + 1 for f in item.frames if first <= f.release < last)
    candidates = set(all_plans)
    horizon = slots(MAX_MARKER_MS, item.slot)
    for cut in sorted(cuts):
        candidates.add(item.fixed(cut))
        candidates.add(item.fixed(cut, copy_rule="source"))
        candidates.add(item.fixed(cut, copy_rule="deadline"))
        candidates.add(item.fixed(cut, hold="drain", copy_rule="deadline"))
        candidates.add(item.fixed(cut, hold="drain", copy_rule="deadline", early_terminal=True))
        for mode in ("both", "deadline"):
            for delay in range(horizon + 1):
                candidates.add(item.fixed(cut, hold="timer", hold_slots=delay, copy_rule=mode))
            candidates.add(item.fixed(cut, hold="marker", hold_slots=horizon, copy_rule=mode))
    minimal = {}
    for plan in sorted(candidates, key=lambda p: (p.overlap, p.cut, p.hold_slots, p.hold, p.copy_rule,
                                                  p.early_terminal, p.downtime)):
        route = item.route(plan)
        minimal.setdefault(route, plan)
    win = {}
    visited = 0
    witness = set(all_plans)
    for route, plan in sorted(minimal.items(), key=lambda kv: (kv[1] not in witness,
                                                                 kv[1].hold_slots, kv[1].overlap)):
        budgets = tuple(b for b in BUDGETS if plan.overlap * item.slot <= b)
        if not budgets:
            continue
        upper = {w: item.solo_bound(route, w) for w in WINDOWS}
        if all((w, b) in win and upper[w] < win[w, b][0]["met"] for w in WINDOWS for b in budgets):
            continue
        score = item.run_route(route, weight)
        visited += 1
        for w in WINDOWS:
            for budget in budgets:
                old = win.get((w, budget))
                if old is None or rank({**score[w], "overlap": plan.overlap * item.slot}) > rank(
                        {**old[0], "overlap": old[1].overlap * item.slot}):
                    win[w, budget] = score[w], plan
    return win, len(minimal), visited


def mixed_row(a, b, alpha):
    fields = (*SCORE_FIELDS, *RESOURCE_FIELDS, "loss")
    row = {**a, **combine({key: a[key] for key in fields}, b, alpha)}
    row.update(family=f'{a["family"]}+{b["family"]}' if alpha else a["family"],
               knobs=json.dumps([json.loads(a["knobs"]), json.loads(b["knobs"]), alpha]))
    return row


def pair_row(method, baseline, strongest, budget, contrast):
    meta = {key: method[key] for key in ("cell", "seed", "w", "t_obs_ms", "attainable", "weight",
                                         "control_met", "control_rival_met", "control_be_bytes")}
    row = {**meta, "budget": budget, "contrast": contrast, "strongest_unmatched": strongest["family"],
           "strongest_unmatched_knobs": strongest["knobs"], "strongest_unmatched_loss": strongest["loss"],
           "strongest_unmatched_met": strongest["met"], "strongest_unmatched_overlap": strongest["overlap"]}
    for role, arm in (("baseline", baseline), ("method", method)):
        for key in ("family", "knobs", "loss", *SCORE_FIELDS, *RESOURCE_FIELDS):
            row[f"{role}_{key}"] = arm[key]
    row["gain"] = method["met"] - baseline["met"]
    return row


def run_cell(task):
    cell, panel, part, out, train_seeds, explore_seeds, signature = task
    wall, cpu = perf_counter(), process_time()
    identifier = cell_id(cell)
    tag = out / "cells" / identifier
    if (tag / "done.json").exists():
        previous = json.loads((tag / "done.json").read_text())
        if previous.get("signature") != signature:
            raise ValueError(f"Resume signature mismatch in {tag}; choose a new output directory")
        return identifier, "resume"
    tag.mkdir(parents=True, exist_ok=True)
    use_methods = part == "full"
    families = FAMILIES if use_methods else BASE
    s = scenario(cell)
    mapping = memberships(cell, families)
    items = tuple(SeedRun(cell, s, seed) for seed in train_seeds)
    weight = choose_weight(items)
    rows = []
    controls = []
    tuning = defaultdict(list)
    slot_runs = 0
    for item in items:
        for w, score in item.control_score(weight).items():
            controls.append(row_for(item, weight, "CONTROL", (), "train", None, score, w, BUDGETS))
        for (family, params), budgets in mapping.items():
            arm = score_rows(item, weight, family, params, "train", budgets)
            tuning[family, params].extend(arm.values())
        slot_runs += item.slot_runs
        item.route_cache.clear()
    del items, item
    for tuning_rows in tuning.values():
        rows.extend(tuning_rows)
    choices = select(cell, tuning, families)
    comparisons = []
    counts = []
    for seed in explore_seeds:
        item = SeedRun(cell, s, seed)
        for w, score in item.control_score(weight).items():
            controls.append(row_for(item, weight, "CONTROL", (), "explore", None, score, w, BUDGETS))
        # All eligible points are retained to reconstruct the held-out frontier;
        # only choices selected on train are used in comparisons.
        test = {action: score_rows(item, weight, *action, "explore", mapping[action])
                for action in mapping}
        for arm in test.values():
            rows.extend(arm.values())
        all_plans = tuple(item.action(family, params) for family, params in mapping if family != "B1")
        winners, n_routes, n_eval = oracle(item, weight, all_plans)
        counts.append(dict(cell=identifier, seed=seed, attainable=int(item.attainable),
                           unique_routes=n_routes, visited_routes=n_eval, physical_slot_runs=item.slot_runs))
        for (w, budget), (score, plan) in winners.items():
            row = row_for(item, weight, "OR", (), "explore", plan, score, w, (budget,))
            rows.append(row)
            overall = (row, *(arm[w] for action, arm in test.items() if action[0] == "B1"))
            upper = max(overall, key=rank)
            rows.append(dict(upper, family="OR-all", budget_membership=str(budget)))
            for action in mapping:
                arm = test[action][w]
                bound = upper if action[0] == "B1" else row
                if arm["overlap"] <= budget and arm["met"] > bound["met"]:
                    raise AssertionError((identifier, seed, w, budget, action, arm, bound))
        for w, budget, contrast, method, (a, b, alpha), strongest in choices:
            reference = mixed_row(test[a][w], test[b][w], alpha)
            if contrast == "premise":
                score, plan = winners[w, budget]
                outcome = row_for(item, weight, "OR", (), "explore", plan, score, w, (budget,))
            else:
                outcome = test[method][w]
            comparisons.append(pair_row(outcome, reference, test[strongest][w], budget, contrast))
            if contrast in ("M2", "M2q", "M2e"):
                ref_family = "M1" if contrast == "M2" else "M2"
                same = test[ref_family, method[1]][w]
                comparisons.append(pair_row(outcome, same, test[strongest][w], budget,
                                            f"{contrast}_vs_{ref_family}_same_knobs"))
        slot_runs += item.slot_runs
    write_csv(tag / "arms.csv", (*controls, *rows))
    write_csv(tag / "pairs.csv", comparisons)
    write_csv(tag / "oracle.csv", counts)
    stats = dict(cell=identifier, panel=panel, part=part, weight=weight, slot_runs=slot_runs,
                 cpu_s=process_time() - cpu, wall_s=perf_counter() - wall, **asdict(cell),
                 region=cell.region, reviewer=int(cell.reviewer), change_bound_ms=cell.change_bound,
                 signature=signature)
    temp = tag / "done.tmp"
    temp.write_text(json.dumps(stats, indent=2) + "\n")
    temp.replace(tag / "done.json")
    return identifier, stats


def write_csv(file, rows):
    rows = tuple(rows)
    if not rows:
        return
    temp = file.with_suffix(".tmp")
    with temp.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    temp.replace(file)


def experiment_signature(panel, part, train, explore):
    root = Path(__file__).resolve().parents[1]
    digest = hashlib.sha256(json.dumps([panel, part, train, explore]).encode())
    files = (*sorted((root / "p3m").glob("*.py")), root / "runs/r2b.py",
             root / "runs/r2b_config.py", root / "runs/e3_config.py", WORKSPACE / "M2_params/params.yaml")
    for path in files:
        digest.update(path.name.encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", choices=("pilot", "core", "reviewer", "hold", "replay", "full"),
                        required=True)
    parser.add_argument("--part", choices=("premise", "full"), default="full")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=1)
    parser.add_argument("--pilot-seeds", type=int, choices=(1, 2), default=1)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--shard", type=int, default=0)
    args = parser.parse_args()
    if not 0 <= args.shard < args.shards:
        parser.error("shard must be in [0, shards)")
    if set(TRAIN) & set(EXPLORE):
        raise ValueError("Train and explore seeds must be disjoint")
    source = dict(pilot=pilot_cells, core=core_cells, reviewer=reviewer_cells, hold=hold_cells,
                  replay=replay_cells, full=full_cells)
    cells = islice(source[args.panel](), args.shard, None, args.shards)
    train = TRAIN[:args.pilot_seeds] if args.panel == "pilot" else TRAIN
    explore = EXPLORE[:args.pilot_seeds] if args.panel == "pilot" else EXPLORE
    signature = experiment_signature(args.panel, args.part, train, explore)
    tasks = ((cell, args.panel, args.part, args.out, train, explore, signature) for cell in cells)
    if args.workers == 1:
        for task in tasks:
            print(*run_cell(task), flush=True)
    else:
        with ProcessPoolExecutor(args.workers) as pool:
            for result in pool.map(run_cell, tasks, buffersize=2):
                print(*result, flush=True)


if __name__ == "__main__":
    main()

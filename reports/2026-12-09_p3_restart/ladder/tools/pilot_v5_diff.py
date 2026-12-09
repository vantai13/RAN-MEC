"""Diff paired pilot runs by score, tuning, and fixed-plan routing. Codex, L_FIX4."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
from functools import partial
import gzip
from itertools import product
import json
from pathlib import Path
from unittest.mock import patch

WINDOWS = (100, 200)
BRANCHES = ("correct", "wrong")
SEEDS = (88100, 88101)
PUBLISHED = ("L0", "L1", "L2", "L3", "L4", "L5")
TRAINED = "train_selected_best_published"
FIXED = "L5-fixed-3x"
ORACLES = {"copy-based oracle": "copy_based_oracle", "extended oracle": "extended_oracle"}
HINDSIGHT_ARMS = {"hindsight_best_stage1": PUBLISHED[:3], "hindsight_best_stage2": PUBLISHED[:4],
                  "hindsight_best_stage3": PUBLISHED[:5], "hindsight_best_published_on_pilot": PUBLISHED}
WIRE = ("ho", "resume", "target_out", "target_back", "commit", "end_break",
        "early_freeze", "state_transfers", "input_transfers")


def key(value):
    return value[0], tuple(value[1])


def label(pick):
    return f"{pick[0]}:" + "/".join(map(str, pick[1]))


def read_cell(path):
    episode, candidates, oracle = {}, defaultdict(dict), {}
    with gzip.open(path, "rt") as source:
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind == "cell":
                cell = row
            if kind == "tuned":
                tuned = {arm: key(pick) for arm, pick in row["configurations"].items()}
            if kind == "episode":
                episode[row["split"], row["seed"]] = row
            if kind == "candidate":
                idx = tuple(row[f] for f in ("split", "seed", "branch", "window_ms"))
                candidates[idx][key((row["arm"], row["knobs"]))] = row
            if kind in ORACLES.values():
                oracle[kind, row["seed"], row["branch"], row["window_ms"]] = row
    return cell, tuned, episode, candidates, oracle


def selected(data):
    cell, tuned, episode, cand, oracle = data
    order = dict.fromkeys(cand["train", 18000, "correct", 200])
    order = {option: i for i, option in enumerate(order)}
    prob = round(cell["configuration"]["accuracy"] * 1000)
    train = [seed for split, seed in episode if split == "train"]
    weights = dict(zip(BRANCHES, (prob, 1000 - prob), strict=True))

    def rank(options, split, seeds, window):
        def points(option):
            return tuple(sum(weights[b] * cand[split, s, b, window][option][metric]
                             for s, b in product(seeds, BRANCHES))
                         for metric in ("met", "rival_met")) + (-order[option],)
        return max(options, key=points)

    baseline = rank((tuned[a] for a in PUBLISHED), "train", train, 200)
    fixed = rank((k for k in order if k[0] == "L5" and k[1][-1] == 3), "train", train, 200)
    if TRAINED in tuned:
        assert (tuned[TRAINED], tuned[FIXED]) == (baseline, fixed)
    tuned.update({TRAINED: baseline, FIXED: fixed,
                  "L1@L4-radio": ("L1", tuned["L4"][1]), "L1-ew@L4-radio": ("L1-ew", tuned["L4"][1])})
    menu = tuple(k for k in order if k[0] != "L5-coord")
    rows = {}
    for window in WINDOWS:
        choices = dict(tuned)
        choices.update({name: rank([tuned[arm] for arm in arms], "pilot", SEEDS, window)
                        for name, arms in HINDSIGHT_ARMS.items()})
        choices["hindsight_best_static"] = rank(menu, "pilot", SEEDS, window)
        for seed in SEEDS:
            picks = dict(choices, hindsight_best_per_seed=rank(menu, "pilot", (seed,), window))
            for branch in BRANCHES:
                for arm, pick in picks.items():
                    rows[arm, seed, branch, window] = pick, cand["pilot", seed, branch, window][pick]
                for arm, kind in ORACLES.items():
                    record = oracle[kind, seed, branch, window]
                    rows[arm, seed, branch, window] = None, record
    return rows, weights


def prepare(old_dir, new_dir, output):
    cases, tracks, routes, forced, coverage = [], [], [], [], []
    for path in sorted(new_dir.glob("*.jsonl.gz")):
        old, new = (read_cell(directory / path.name) for directory in (old_dir, new_dir))
        v4, weights = selected(old)
        v5, _ = selected(new)
        cell, _, episodes, candidates, _ = new
        meta = dict(cell=cell["cell"], region=cell["region"], configuration=cell["configuration"])
        old_cases, route_cases = {}, {}
        for (arm, seed, branch, window), (pick, new_row) in v5.items():
            old_pick, old_row = v4[arm, seed, branch, window]
            old_static = None if pick is None else old[3]["pilot", seed, branch, window].get(pick)
            route_id = json.dumps(new_row["plan"], sort_keys=True)
            entry = route_cases.setdefault((seed, route_id), len(route_cases))
            if pick is not None and old_static is None:
                old_id = old_cases.setdefault((seed, branch, pick), len(old_cases))
            else:
                old_id = None
            old_choice = label(old_pick) if old_pick else old_row["choice"]
            new_choice = label(pick) if pick else new_row["choice"]
            cases.append(dict(cell=meta["cell"], region=meta["region"], arm=arm, seed=seed, branch=branch,
                              window_ms=window, weight=weights[branch], offered=new_row["offered"],
                              old_choice=old_choice, new_choice=new_choice, old_met=old_row["met"],
                              old_static_met=None if old_static is None else old_static["met"],
                              old_id=old_id, route_id=entry, met=new_row["met"],
                              old_upper=old_row.get("oracle_upper_bound"), upper=new_row.get("oracle_upper_bound"),
                              route_changed_frames=new_row.get("route_changed_frames"),
                              route_crossing_changed_frames=new_row.get("route_crossing_changed_frames")))
        tracks.extend(dict(cell=meta["cell"], configuration=meta["configuration"], id=index,
                           seed=seed, branch=branch, pick=pick)
                      for (seed, branch, pick), index in old_cases.items())
        routes.append(dict(**meta, jobs=[dict(seed=seed, plan=json.loads(plan), id=index)
                                         for (seed, plan), index in route_cases.items()]))
        train = tuple(seed for split, seed in episodes if split == "train")
        options = candidates["train", train[0], "correct", 200]
        for arm in dict.fromkeys(k[0] for k in options):
            menu = [k for k in options if k[0] == arm]
            sigs, scores = set(), set()
            for pick in menu:
                rows = [candidates["train", seed, b, 200][pick] for seed, b in product(train, BRANCHES)]
                sigs.add(tuple(json.dumps([r["plan"][field] for field in WIRE]) for r in rows))
                scores.add(tuple((r["met"], r["rival_met"]) for r in rows))
            coverage.append(dict(cell=meta["cell"], region=meta["region"], arm=arm,
                                 configurations=len(menu), distinct_wire_plans=len(sigs),
                                 distinct_w200_score_vectors=len(scores), train_seeds=len(train)))
        for (split, seed), row in episodes.items():
            features = row["observations"]
            forced.append(dict(cell=meta["cell"], region=meta["region"], split=split, seed=seed,
                               reference_rlf_forced=features["L0:3/0"]["rlf_forced"],
                               any_rlf_forced=any(obs["rlf_forced"] for obs in features.values()),
                               rlf_configurations=sum(obs["rlf_forced"] for obs in features.values()),
                               configurations=len(features)))
    (output / "diff_cases.json").write_text(json.dumps(dict(cases=cases, old=tracks, route=routes)) + "\n")
    write_csv(output / "train_coverage.csv", coverage)
    write_csv(output / "rlf_forced.csv", forced)


def write_csv(path, rows):
    with path.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def old_scores(rows):
    from p3m.coupling import Evaluation
    from p3m.ladder import LadderCell, arm_plan

    evaluations = {}
    result = {}
    for row in rows:
        seed = row["seed"]
        if seed not in evaluations:
            evaluations[seed] = Evaluation(LadderCell(**row["configuration"]), seed, "slot")
        evaluation = evaluations[seed]
        arm, knobs = key(row["pick"])
        plan = arm_plan(evaluation.ep, arm, knobs, row["branch"] == "correct")
        met, _ = evaluation.slot_met(plan)
        result[row["id"]] = [int((met & w).sum()) for w in evaluation.ep.windows]
    return rows[0]["cell"], result


def decode_plan(fields):
    from p3m.mobility import Plan
    from p3m.resync_slot import ResyncTrace

    plan = dict(fields)
    for field in ("state_transfers", "input_transfers"):
        plan[field] = tuple(map(tuple, plan[field]))
    if plan["early_freeze"] is not None:
        plan["early_freeze"] = tuple(plan["early_freeze"])
    if plan["resync"] is not None:
        plan["resync"] = ResyncTrace(**plan["resync"])
    return Plan(**plan)


def v4_route_scores(group):
    from p3m.coupling import Evaluation
    from p3m.ladder import LadderCell
    from p3m.ladder_link import arrivals
    evaluations = {}
    result = {}
    with patch("p3m.ladder_link.arrivals", partial(arrivals, v4_route=True)):
        for row in group["jobs"]:
            seed = row["seed"]
            if seed not in evaluations:
                evaluations[seed] = Evaluation(LadderCell(**group["configuration"]), seed, "slot")
            evaluation = evaluations[seed]
            met, _ = evaluation.slot_met(decode_plan(row["plan"]))
            result[row["id"]] = [int((met & w).sum()) for w in evaluation.ep.windows]
    return group["cell"], result


def bridge(mode, output, workers):
    data = json.loads((output / "diff_cases.json").read_text())
    if mode == "old":
        groups = defaultdict(list)
        for row in data["old"]:
            groups[row["cell"]].append(row)
        compute, args = old_scores, groups.values()
    else:
        compute, args = v4_route_scores, data["route"]
    with ProcessPoolExecutor(max_workers=workers) as executor:
        scores = dict(executor.map(compute, args))
    (output / f"diff_{mode}_scores.json").write_text(json.dumps(scores) + "\n")


def finish(output):
    data = json.loads((output / "diff_cases.json").read_text())["cases"]
    fixed = json.loads((output / "diff_old_scores.json").read_text())
    route = json.loads((output / "diff_route_scores.json").read_text())
    summed, routes = defaultdict(Counter), defaultdict(set)
    panel_cells = defaultdict(set)
    for row in data:
        cell, arm, seed, branch, window = (row[field] for field in ("cell", "arm", "seed", "branch", "window_ms"))
        panel = "main" if row["region"] == "sourced_profiles" else "sensitivity"
        panel_cells[panel].add(cell)
        fixed_id, route_id = row.pop("old_id"), row.pop("route_id")
        if fixed_id is not None:
            row["old_static_met"] = fixed[cell][str(fixed_id)][WINDOWS.index(window)]
        old_route = route[cell][str(route_id)][WINDOWS.index(window)]
        row["v5_plan_v4_route_met"] = old_route
        old_static = row["old_static_met"]
        row["selection_delta"] = None if old_static is None else old_static - row["old_met"]
        row["plan_timing_delta"] = old_route - (row["old_met"] if old_static is None else old_static)
        row["routing_delta"] = row["met"] - old_route
        expected_delta = row["met"] - row["old_met"]
        assert expected_delta == (row["selection_delta"] or 0) + row["plan_timing_delta"] + row["routing_delta"]
        row["delta"] = expected_delta
        for view, share in ((branch, 1000), ("weighted", row["weight"])):
            group = summed[panel, window, arm, view]
            for field in ("offered", "old_met", "met", "selection_delta", "plan_timing_delta",
                          "routing_delta", "delta", "old_upper", "upper"):
                if row[field] is not None:
                    group[field] += row[field] * share
        for field in ("route_changed_frames", "route_crossing_changed_frames"):
            for frame in row[field] or ():
                for group in (panel, "all"):
                    routes[group, window, field].add((cell, seed, frame))
                    routes[group, window, field + "_occurrences"].add((cell, seed, branch, arm, frame))

    summary = []
    for (panel, window, arm, view), fields in sorted(summed.items()):
        rows = fields.copy()
        if arm not in ORACLES:
            rows["old_upper"] = rows["upper"] = None
        else:
            rows["selection_delta"] = None
        summary.append(dict(panel=panel, window_ms=window, arm=arm, branch=view,
                            handovers=len(SEEDS) * len(panel_cells[panel]),
                            **{field: None if rows[field] is None else rows[field] / 1000
                               for field in ("offered", "old_met", "met", "selection_delta", "plan_timing_delta",
                                             "routing_delta", "delta", "old_upper", "upper")}))
    write_csv(output / "diff_v4_v5_detail.csv", data)
    write_csv(output / "diff_v4_v5.csv", summary)
    write_csv(output / "route_frames.csv", [dict(group=group, window_ms=window, metric=metric, frames=len(keys))
                                            for (group, window, metric), keys in sorted(routes.items())])
    print(f"DIFF PASS fixed-plan comparisons={len(data)} summary_rows={len(summary)}")


def route_menu_cell(path):
    import numpy as np
    from p3m.coupling import Evaluation
    from p3m.ladder import LadderCell
    from p3m.ladder_link import arrivals

    cell, _, _, candidates, oracles = read_cell(path)
    offered, changed, crossing = Counter(), defaultdict(set), defaultdict(set)
    comparisons = Counter()
    for seed in SEEDS:
        evaluation = Evaluation(LadderCell(**cell["configuration"]), seed, "slot")
        ep = evaluation.ep
        for window, cohort in zip(WINDOWS, ep.windows, strict=True):
            offered[window] += int(cohort.sum())
        for branch in BRANCHES:
            records = [(r["arm"], r) for r in candidates["pilot", seed, branch, 200].values()]
            records += [(name, oracles[kind, seed, branch, w])
                        for name, kind in ORACLES.items() for w in WINDOWS]
            for arm, row in records:
                plan = decode_plan(row["plan"])
                # All packets that can remain in the FIFO lie in the W200 cohort here.
                if ep.start + ep.traffic.deadline < plan.ho <= ep.ends[-1] and arm not in ORACLES:
                    fifo = row["fifo_bytes"]
                else:
                    scoring_key = evaluation.score_key(plan)
                    if scoring_key not in evaluation.all_fifo_bytes:
                        evaluation.slot_met(plan)
                    fifo = evaluation.all_fifo_bytes[scoring_key]
                current, _, _, hops = arrivals(ep, plan, fifo_bytes=fifo, details=True)
                old, _, _, previous_hops = arrivals(ep, plan, fifo_bytes=fifo, details=True, v4_route=True)
                hop_diff = hops != previous_hops
                any_diff = (current != old) | hop_diff
                for window, cohort in zip(WINDOWS, ep.windows, strict=True):
                    if arm in ORACLES and window != row["window_ms"]:
                        continue
                    for group in (arm, "all"):
                        comparisons[group, window] += int(cohort.sum())
                        changed[group, window].update((cell["cell"], seed, int(i))
                                                      for i in np.flatnonzero(cohort & any_diff))
                        crossing[group, window].update((cell["cell"], seed, int(i))
                                                       for i in np.flatnonzero(cohort & hop_diff))
    panel = "main" if cell["region"] == "sourced_profiles" else "sensitivity"
    return panel, offered, comparisons, changed, crossing


def route_menu(raw, output, workers):
    offered, comparisons = defaultdict(Counter), Counter()
    changed, crossing = defaultdict(set), defaultdict(set)
    with ProcessPoolExecutor(max_workers=workers) as executor:
        for panel, n, cases, arrivals_changed, hops_changed in executor.map(
                route_menu_cell, sorted(raw.glob("*.jsonl.gz"))):
            for group in ("all", panel):
                offered[group].update(n)
                for key, count in cases.items():
                    comparisons[(group, *key)] += count
                    changed[(group, *key)].update(arrivals_changed[key])
                    crossing[(group, *key)].update(hops_changed[key])
    result = [dict(group=group, arm=arm, window_ms=window, offered_unique_frames=offered[group][window],
                   frame_plan_comparisons=n, changed_unique_frames=len(changed[group, arm, window]),
                   changed_crossing_unique_frames=len(crossing[group, arm, window]))
              for (group, arm, window), n in sorted(comparisons.items())]
    write_csv(output / "route_menu_frames.csv", result)
    print(f"ROUTE_MENU PASS groups={len(result)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "old", "route", "finish", "route-menu"))
    parser.add_argument("output", type=Path)
    parser.add_argument("--old-raw", type=Path)
    parser.add_argument("--new-raw", type=Path)
    parser.add_argument("--workers", type=int, default=7)
    args = parser.parse_args()
    if args.mode == "prepare":
        prepare(args.old_raw, args.new_raw, args.output)
    elif args.mode == "finish":
        finish(args.output)
    elif args.mode == "route-menu":
        route_menu(args.new_raw, args.output, args.workers)
    else:
        bridge(args.mode, args.output, args.workers)


if __name__ == "__main__":
    main()

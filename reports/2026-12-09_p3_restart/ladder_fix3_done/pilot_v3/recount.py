"""Đếm lại FIX3 từ raw gzip, dựa trên V_ladder/recount.py, dùng thư viện chuẩn."""

import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import gzip
from itertools import product
import json
from math import isclose
from pathlib import Path
from statistics import mean


RADIO = ((3, 0), (3, 40), (4, 40), (5, 64), (3, 80), (3, 160), (3, 256), (3, 320))
WIDE = RADIO + tuple(r for r in product((3, 4, 5), (0, 40, 64, 80, 128, 160, 256, 320)) if r not in RADIO)
GRID = {
    "L0": WIDE, "L1": WIDE,
    "L2": tuple((*r, i) for r, i in product(RADIO, (1, 2, 3))),
    "L3": tuple((*r, i) for r, i in product(RADIO, (50, 100, 200))),
    "L4": WIDE, "L1-ew": WIDE,
    "REF": tuple((*r, h, rule) for r, (h, rule) in
                 product(RADIO, ((0, "ready"), (80, "first"), (0, "anchor_timer")))),
}
OPTIONS = tuple((arm, k) for arm, grid in GRID.items() for k in grid)
ORDER = {key: i for i, key in enumerate(OPTIONS)}
PUBLISHED = ("L0", "L1", "L2", "L3", "L4")
BRANCHES = ("correct", "wrong")
WINDOWS = (100, 200)
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
ORACLE = "copy-based oracle"
CELLS = dict(sourced_profiles=324, extended_sensitivity=21,
             emp_model_sensitivity=110, sim_model_sensitivity=330)


def require(condition, context):
    if not condition:
        raise ValueError(context)


def insert(mapping, key, value):
    require(key not in mapping, ("trùng khóa raw", key))
    mapping[key] = value


def read_raw(path):
    groups = defaultdict(dict)
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind in ("cell", "tuned"):
                insert(groups, kind, row)
                continue
            key = row["split"], row["seed"]
            if kind != "episode":
                key = (*key, row["branch"])
            if kind in ("candidate", "copy_based_oracle"):
                key = (*key, row["window_ms"])
            if kind == "candidate":
                insert(groups[kind].setdefault(key, {}), (row["arm"], tuple(row["knobs"])), row)
            else:
                insert(groups[kind], key, row)
    return groups


def select(choices, episodes, weights):
    def ordering(key):
        met = sum(weights[branch] * scores[key]["met"] for branch, scores in episodes)
        rival = sum(weights[branch] * scores[key]["rival_met"] for branch, scores in episodes)
        return -met, -rival, ORDER[key]

    return min(choices, key=ordering)


def check_row(row, reference, cfg):
    plan = row["plan"]
    require(row["offered"] == reference["offered"] > 0, "cohort protected đổi")
    require(row["rival_offered"] == reference["rival_offered"] > 0, "cohort rival đổi")
    require(row["rival_reference_met"] == reference["rival_met"], "mốc rival sai")
    for field in ("", "rival_"):
        require(0 <= row[field + "met"] <= row[field + "offered"], "số frame ngoài miền")
    require(row["state_mb"] == plan["copied_mb"] >= row["wrong_mb"] == plan["wrong_mb"] >= 0,
            "state hoặc byte nhầm đích sai")
    require(min(row["path_bytes"], row["fifo_bytes"]) >= 0, "byte payload âm")
    counted = row["state_mb"] + (row["path_bytes"] + row["fifo_bytes"]) / 1_000_000
    require(isclose(counted, row["inter_edge_mb"]), "tổng byte sai")
    require(isclose(row["state_mb"], sum(x[1] for x in plan["state_transfers"]), abs_tol=1e-8),
            "lịch truyền state và tổng byte lệch")
    require(row["service_freeze_ms"] == (plan["end_break"] - plan["commit"]) / 2, "freeze sai")
    require(row["actual_hint_lead_ms"] == (plan["ho"] - plan["hint_slot"]) / 2 == cfg["lead"], "lead sai")
    expected = None if row["copy_duration_ms"] is None else max(0, (plan["end_break"] - plan["ho"]) / 2)
    require(row["blocking_ms"] == expected, "blocking sai")
    if row["kind"] == "candidate" and row["arm"] == "L3":
        require(row["target_met"] == (row["copy_duration_ms"] <= row["knobs"][-1]),
                "target MOSE sai")


def audit_cell(path, summary, totals, counts, times):
    groups = read_raw(path)
    header = groups["cell"]
    cell, cfg, region = header["cell"], header["configuration"], header["region"]
    require(path.name == cell + ".jsonl.gz", cell)
    counts["cells"] += 1
    counts["main_cells"] += region == "sourced_profiles"
    accuracy = Fraction(str(cfg["accuracy"]))
    require(accuracy == {"misc": Fraction(924, 1000), "driving": Fraction(929, 1000),
                         "train": Fraction(977, 1000)}[cfg["trace_class"]], "trọng số sai")
    weights = {"correct": accuracy, "wrong": 1 - accuracy}
    episode_keys = set(product(("train",), TRAIN)) | set(product(("pilot",), PILOT))
    candidates = groups["candidate"]
    oracle = groups["copy_based_oracle"]
    require(groups["episode"].keys() == episode_keys, (cell, "seeds"))
    require(groups["branch"].keys() == {(*key, b) for key in episode_keys for b in BRANCHES}, "branches")
    require(candidates.keys() == {(*key, b, w) for key in episode_keys for b, w in product(BRANCHES, WINDOWS)}, cell)
    require(oracle.keys() == set(product(("pilot",), PILOT, BRANCHES, WINDOWS)), cell)
    require(groups["sanity"].keys() == set(product(("pilot",), PILOT, BRANCHES)), cell)
    require(len({row["radio_sha256"] for row in groups["episode"].values()}) == len(episode_keys),
            (cell, "chữ ký radio trùng giữa seed"))
    for (split, seed), row in groups["episode"].items():
        times[region, split].append(row["cpu_s"])
        counts[split + "_episodes"] += 1
        for branch in BRANCHES:
            require(Fraction(str(groups["branch"][split, seed, branch]["weight"])) == weights[branch],
                    "trọng số raw sai")
            counts[split + "_branches"] += 1

    train = [(branch, candidates["train", seed, branch, 200]) for seed, branch in product(TRAIN, BRANCHES)]
    tuned = {arm: select(((arm, knobs) for knobs in grid), train, weights) for arm, grid in GRID.items()}
    for arm, timer in (("REF-A3", False), ("REF-timer", True)):
        tuned[arm] = select((("REF", k) for k in GRID["REF"] if (k[-1] == "anchor_timer") == timer),
                            train, weights)
    saved = {arm: (original, tuple(knobs)) for arm, (original, knobs) in groups["tuned"]["configurations"].items()}
    require(tuned == saved, (cell, tuned, saved))
    counts["train_choices"] += len(tuned)
    for (split, seed, branch, window), scores in candidates.items():
        require(scores.keys() == set(OPTIONS), "thiếu cấu hình")
        ref = scores[("L1", WIDE[0]) if split == "train" else tuned["L1"]]
        paired = candidates[split, seed, "correct", window]
        for key, row in scores.items():
            check_row(row, ref, cfg)
            require(row["offered"] == paired[key]["offered"] and row["plan"]["ho"] == paired[key]["plan"]["ho"],
                    "hai nhánh khác cohort hoặc HO")
            counts["candidate_rows"] += 1
        if split == "pilot":
            o = oracle[split, seed, branch, window]
            check_row(o, ref, cfg)
            sanity = groups["sanity"][split, seed, branch]
            i = WINDOWS.index(window)
            require(sanity["upper_bound"][i] == o["oracle_upper_bound"]
                    and sanity["exact"][i] == o["oracle_exact"]
                    and sanity["actions"] == sanity["scored"] + sanity["pruned"] + sanity["unresolved"],
                    "chứng nhận oracle")
            require(max(r["met"] for r in scores.values()) <= o["met"] <= o["oracle_upper_bound"] <= o["offered"],
                    "dominance hoặc upper bound sai")
            require(o["oracle_exact"] == (o["oracle_upper_bound"] == o["met"]), "exact sai")
            counts["dominance"] += len(scores)
            counts["oracle_windows"] += 1
            counts["exact_windows"] += o["oracle_exact"]

    panel = "main" if region == "sourced_profiles" else "sensitivity"
    for w in WINDOWS:
        pilot = [(b, candidates["pilot", seed, b, w]) for seed, b in product(PILOT, BRANCHES)]
        picks = dict(tuned)
        picks.update({"L1@L4-radio": ("L1", tuned["L4"][1]), "L1-ew@L4-radio": ("L1-ew", tuned["L4"][1])})
        for name, arms in (("best_stage1", PUBLISHED[:3]), ("best_stage2", PUBLISHED[:4]),
                           ("best_published_on_pilot", PUBLISHED)):
            picks[name] = select([tuned[arm] for arm in arms], pilot, weights)
        picks[ORACLE] = None
        for name, key in picks.items():
            for branch in ("weighted", *BRANCHES):
                branches = BRANCHES if branch == "weighted" else (branch,)
                observed = Counter()
                for seed, b in product(PILOT, branches):
                    p = weights[b] if branch == "weighted" else 1
                    o = oracle["pilot", seed, b, w]
                    row = o if key is None else candidates["pilot", seed, b, w][key]
                    for metric in ("met", "offered"):
                        observed[metric] += p * row[metric]
                    observed["menu_oracle_met"] += p * o["met"]
                    observed["oracle_upper_bound"] += p * o["oracle_upper_bound"]
                observed["episodes"] = len(PILOT)
                saved = summary.pop((cell, name, w, branch))
                for key_metric, value in observed.items():
                    require(isclose(float(saved[key_metric]), value, abs_tol=1e-9), (cell, branch, name, key_metric))
                counts["summary_rows"] += 1
                totals[panel, w, branch, name].update(observed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot", type=Path, help="thư mục replay")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    summary = {}
    for panel in ("main", "sensitivity"):
        with (args.pilot / f"summary_{panel}.csv").open() as source:
            for row in csv.DictReader(source):
                insert(summary, (row["cell"], row["arm"], int(row["window_ms"]), row["branch"]), row)
    totals, counts, times = defaultdict(Counter), Counter(), defaultdict(list)
    for path in sorted((args.pilot / "raw").glob("*.jsonl.gz")):
        audit_cell(path, summary, totals, counts, times)
    require(counts["cells"] == 7 and counts["main_cells"] == 3 and not summary, counts)
    with (args.output / "aggregate.csv").open("w", newline="") as output:
        fields = ("panel", "window_ms", "branch", "arm", "met", "offered", "episodes",
                  "menu_oracle_met", "oracle_upper_bound", "menu_gap_per_ho", "upper_gap_per_ho")
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for (panel, w, branch, arm), values in sorted(totals.items()):
            writer.writerow(dict(panel=panel, window_ms=w, branch=branch, arm=arm,
                                 **{k: float(v) if isinstance(v, Fraction) else v for k, v in values.items()},
                                 menu_gap_per_ho=float((values["menu_oracle_met"] - values["met"]) / values["episodes"]),
                                 upper_gap_per_ho=float((values["oracle_upper_bound"] - values["met"]) / values["episodes"])))
    with (args.output / "decision_projection.csv").open("w", newline="") as output:
        fields = ("region", "cells", "train_samples", "pilot_samples", "train_cpu_s", "pilot_cpu_s",
                  "projected_cpu_s", "wall_h_32", "wall_h_12")
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        projection = 0
        for region, cells in CELLS.items():
            train, pilot = times[region, "train"], times[region, "pilot"]
            cpu = cells * (10 * mean(train) + 20 * mean(pilot))
            writer.writerow(dict(region=region, cells=cells, train_samples=len(train), pilot_samples=len(pilot),
                                 train_cpu_s=mean(train), pilot_cpu_s=mean(pilot), projected_cpu_s=cpu,
                                 wall_h_32=cpu / (32 * .9 * 3600), wall_h_12=cpu / (12 * .9 * 3600)))
            projection += cpu
        writer.writerow(dict(region="total", cells=sum(CELLS.values()), train_samples=counts["train_episodes"],
                             pilot_samples=counts["pilot_episodes"], projected_cpu_s=projection,
                             wall_h_32=projection / (32 * .9 * 3600), wall_h_12=projection / (12 * .9 * 3600)))
    print(json.dumps(dict(sorted(counts.items())), sort_keys=True))
    print(f"RECOUNT PASS · projected_cpu_s={projection:.3f}")


if __name__ == "__main__":
    main()

"""The decision rule transcribed before the grid run."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import json
from pathlib import Path
from statistics import mean
import sys

from premise import CONFIG

KEY = ("k", "gbps", "model", "prediction_m")
METRICS = ("slo_share", "worst_sit_ms", "mean_itl_penalty_ms", "wasted_bytes")
PRED = ("P3", "P3b")
TRUE = ("P3_true", "P3b_true")


def summarize(rows):
    per_run = defaultdict(list)
    for row in rows:
        cell = (int(row["k"]), float(row["gbps"]), row["model"], row["prediction_m"])
        per_run[cell, row["arm"], int(row["seed"])].append(row)
    by_cell = defaultdict(list)
    for (cell, arm, _), group in per_run.items():
        assert len(group) == cell[0]
        by_cell[cell, arm].append({
            "hits": sum(int(r["met"]) for r in group),
            "worst": max(float(r["sit_ms"]) for r in group),
            "itl": mean(float(r["itl_penalty_ms"]) for r in group),
            "waste": sum(float(r["wasted_bytes"]) for r in group),
            "examined": int(group[0]["oracle_examined"]),
            "floor": int(group[0]["oracle_floor"]),
        })
    cells = defaultdict(dict)
    for (cell, arm), groups in sorted(by_cell.items()):
        assert len(groups) == CONFIG["seeds"]
        n = len(groups) * cell[0]
        hit_count = sum(g["hits"] for g in groups)
        cells[cell][arm] = dict(zip(METRICS, (
            hit_count / n, mean(g["worst"] for g in groups),
            mean(g["itl"] for g in groups), mean(g["waste"] for g in groups))))
        cells[cell][arm].update(hits=hit_count, observations=n,
                                oracle_evals=sum(g["examined"] for g in groups),
                                oracle_floor=sum(g["floor"] for g in groups))
    return cells


def differences(cells):
    for cell, arms in sorted(cells.items()):
        best = min(PRED, key=lambda arm: (-arms[arm]["hits"], arms[arm]["worst_sit_ms"], arm))
        true_best = min(TRUE, key=lambda arm: (-arms[arm]["hits"], arms[arm]["worst_sit_ms"], arm))
        baseline, known, oracle = (arms[a] for a in (best, true_best, "OR"))
        n = baseline["observations"]
        total = Fraction(oracle["hits"] - baseline["hits"], n)
        timing = Fraction(known["hits"] - baseline["hits"], n)
        worst = baseline["worst_sit_ms"] - oracle["worst_sit_ms"]
        worst_timing = baseline["worst_sit_ms"] - known["worst_sit_ms"]
        yield dict(zip(KEY, cell)) | {
            "best": best, "best_true": true_best, "n_ues": n,
            "hit_pp": float(100 * total), "timing_pp": float(100 * timing),
            "allocation_pp": float(100 * (total - timing)),
            "worst_gap_ms": worst, "timing_ms": worst_timing,
            "allocation_ms": worst - worst_timing,
            "paired_timing_pp": 100 * (arms[best + "_true"]["hits"] - baseline["hits"]) / n,
            "paired_timing_ms": baseline["worst_sit_ms"] - arms[best + "_true"]["worst_sit_ms"],
            "clear_share": int(total >= Fraction(1, 10)),
            "clear_worst": int(worst >= 100),
            "near_share": int(abs(total) <= Fraction(1, 20)),
            "p0_all": int(arms["P0"]["hits"] == n),
            "p0_majority": int(arms["P0"]["hits"] * 2 > n),
        }


def count(rows):
    return {
        "cells": len(rows),
        "clear_either": sum(bool(row["clear_share"] or row["clear_worst"]) for row in rows),
        "clear_share": sum(row["clear_share"] for row in rows),
        "clear_worst": sum(row["clear_worst"] for row in rows),
        "near_share": sum(row["near_share"] for row in rows),
        "p0_all": sum(row["p0_all"] for row in rows),
        "p0_majority": sum(row["p0_majority"] for row in rows),
    }


def decision(gaps):
    sourced_rates = CONFIG["sourced_gbps"]
    sourced = [r for r in gaps if r["gbps"] in sourced_rates]
    high = [r for r in sourced if r["gbps"] == max(sourced_rates)]
    core = count(sourced)
    top = count(high)
    clear = [r for r in gaps if r["clear_share"] or r["clear_worst"]]
    stands = (4 * core["clear_either"] >= core["cells"] and top["clear_either"] > 0)
    narrow = bool(clear) and (all(r["gbps"] < min(sourced_rates) for r in clear)
                              or all(r["k"] >= 8 for r in clear))
    fails_share = 4 * core["near_share"] >= 3 * core["cells"]
    fails_detour = 2 * core["p0_all"] > core["cells"]
    flags = {"stands": stands, "narrow": narrow,
             "fails_share": fails_share, "fails_detour": fails_detour}
    # The brief gives overlapping predicates without a precedence rule.
    labels = (["PREMISE STANDS"] if stands else []) + (["PREMISE NARROW"] if narrow else [])
    if fails_share or fails_detour:
        labels.append("PREMISE FAILS")
    verdict = " / ".join(labels) if labels else "UNCLASSIFIED"
    return {"verdict": verdict, "flags": flags, "sourced": core, "largest_sourced": top,
            "all": count(gaps), "by_k": {k: count([r for r in sourced if r["k"] == k])
                                        for k in CONFIG["K"]},
            "by_gbps": {b: count([r for r in gaps if r["gbps"] == b])
                        for b in sorted({r["gbps"] for r in gaps})},
            "by_model": {model: count([r for r in sourced if r["model"] == model])
                         for model in CONFIG["models"]},
            "baseline_choices": dict(Counter(r["best"] for r in sourced)),
            "true_choices": dict(Counter(r["best_true"] for r in sourced))}


def write_csv(path, rows):
    with path.open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main(path):
    with (path / "raw.csv").open(newline="") as source:
        cells = summarize(csv.DictReader(source))
    write_csv(path / "summary.csv", [dict(zip(KEY, cell)) | {"arm": arm} | metrics
              for cell, arms in sorted(cells.items()) for arm, metrics in arms.items()])
    gaps = list(differences(cells))
    write_csv(path / "gaps.csv", gaps)
    result = decision(gaps)
    (path / "verdict.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

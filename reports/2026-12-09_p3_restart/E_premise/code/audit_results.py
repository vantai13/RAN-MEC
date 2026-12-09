"""Check raw measurements independently of the scorer and emit report statistics."""
from collections import defaultdict
import csv
import json
from math import isclose
from pathlib import Path
from random import Random
from statistics import mean, median
import sys

COLUMNS = ("k", "gbps", "model", "prediction_m")
ARMS = ("P0", "P1", "P2", "P3", "P3b", "ctHO", "P3_true", "P3b_true", "OR")


def records(path):
    with path.open(newline="") as handle:
        yield from csv.DictReader(handle)


def main(folder):
    config = json.loads((folder / "config.json").read_text())
    verdict = json.loads((folder / "verdict.json").read_text())
    paired_inputs = {}
    runs = {}
    raw_rows = 0
    for r in records(folder / "raw.csv"):
        cell = tuple(f"{float(r[c]):g}" if c == "gbps" else r[c] for c in COLUMNS)
        arm, seed, ue = r["arm"], int(r["seed"]), int(r["ue"])
        sit, itl, waste = (float(r[k]) for k in ("sit_ms", "itl_ms", "wasted_bytes"))
        hits = int(sit <= config["sit_slo_ms"] + 1e-8 and itl <= config["itl_slo_ms"])
        assert hits == int(r["met"])
        pair = cell, seed, ue
        input_value = tuple(r[k] for k in ("handover_s", "context_tokens", "first_estimate_s",
                                           "revision_s", "revised_estimate_s",
                                           "initial_wrong_target", "detour_added_ms"))
        assert paired_inputs.setdefault(pair, input_value) == input_value
        data = runs.setdefault((cell, arm, seed), {})
        assert ue not in data
        data[ue] = (hits, sit, float(r["itl_penalty_ms"]), waste,
                    int(r["oracle_examined"]), int(r["oracle_floor"]))
        raw_rows += 1

    summary = {}
    episodes = {}
    for (cell, arm, _), data in runs.items():
        assert set(data) == set(range(int(cell[0])))
    for r in records(folder / "summary.csv"):
        cell = tuple(f"{float(r[c]):g}" if c == "gbps" else r[c] for c in COLUMNS)
        arm = r["arm"]
        groups = [list(runs[cell, arm, seed].values()) for seed in range(config["seeds"])]
        hits = sum(ue[0] for group in groups for ue in group)
        n = sum(map(len, groups))
        worst = mean(max(ue[1] for ue in group) for group in groups)
        itl = mean(ue[2] for group in groups for ue in group)
        waste = sum(ue[3] for group in groups for ue in group) / len(groups)
        expected = (hits, n, hits / n, worst, itl, waste)
        cols = ("hits", "observations", "slo_share", "worst_sit_ms", "mean_itl_penalty_ms", "wasted_bytes")
        assert all(isclose(v, float(r[c]), abs_tol=1e-7) for c, v in zip(cols, expected))
        summary[cell, arm] = expected
        episodes[cell, arm] = [(sum(ue[0] for ue in group), max(ue[1] for ue in group))
                               for group in groups]

    cells = sorted({cell for cell, _ in summary})
    sourced = [cell for cell in cells if float(cell[1]) in config["sourced_gbps"]]
    cutoffs = defaultdict(int)
    policy = {}
    gaps = []
    for cell in sourced:
        best = min(("P3", "P3b"), key=lambda a: (-summary[cell, a][0], summary[cell, a][3], a))
        known = min(("P3_true", "P3b_true"),
                    key=lambda a: (-summary[cell, a][0], summary[cell, a][3], a))
        policy[cell] = best, known
        b, t, o = (summary[cell, a] for a in (best, known, "OR"))
        observations = b[1]
        headroom = o[0] - b[0]
        delta_ms = b[3] - o[3]
        high_share = headroom * 10 >= observations
        high_worst = delta_ms >= 100
        cutoffs["clear_either"] += high_share or high_worst
        cutoffs["clear_share"] += high_share
        cutoffs["clear_worst"] += high_worst
        cutoffs["near_share"] += abs(headroom) * 20 <= observations
        cutoffs["p0_all"] += summary[cell, "P0"][0] == observations
        gaps.append((100 * headroom / observations, 100 * (t[0] - b[0]) / observations,
                     100 * (o[0] - t[0]) / observations, delta_ms, b[3] - t[3], t[3] - o[3]))
    assert all(value == verdict["sourced"][key] for key, value in cutoffs.items())

    def profile(selected, selector):
        arms = [summary[c, selector(c)] for c in selected]
        sums = [sum(r[i] for r in arms) for i in range(2)]
        return {"hits": sums[0], "total": sums[1], "slo_pooled_pct": 100 * sums[0] / sums[1],
                "mean_cell_worst_sit_ms": mean(r[3] for r in arms),
                "mean_cell_itl_penalty_ms": mean(r[4] for r in arms),
                "mean_seed_wasted_mb": mean(r[5] for r in arms) / 1e6}

    output = {
        "raw_ue_rows": raw_rows, "paired_ue_inputs": len(paired_inputs), "cells": len(cells),
        "seed_arm_runs": len(runs), "summary_rows_checked": len(summary),
        "sourced_rule_counts": dict(cutoffs),
        "profiles": {a: profile(sourced, lambda c: a) for a in ARMS},
        "oracle_floor_certified_all": sum(data[0][5] for (_, arm, _), data in runs.items()
                                         if arm == "OR"),
        "oracle_candidates_examined_all": sum(data[0][4] for (_, arm, _), data in runs.items()
                                              if arm == "OR"),
        "worst_or_tradeoff_episodes": sum(
            max(ue[1] for ue in data.values()) >
            min(episodes[cell, a][seed][1] for a in ARMS if a not in ("P0", "OR")) + 1e-5
            for (cell, arm, seed), data in runs.items() if arm == "OR"),
    }
    output["profiles"]["BEST"] = profile(sourced, lambda c: policy[c][0])
    output["profiles"]["BEST_true"] = profile(sourced, lambda c: policy[c][1])
    output["gap_mean"] = list(map(mean, zip(*gaps)))
    output["gap_median"] = list(map(median, zip(*gaps)))
    for model in config["models"]:
        selected = [c for c in sourced if c[2] == model]
        output[model] = {name: profile(selected, arm) for name, arm in
                         (("BEST", lambda c: policy[c][0]), ("BEST_true", lambda c: policy[c][1]),
                          ("OR", lambda c: "OR"))}
    example = ("8", "0.1", "Qwen3-14B", "50")
    best, known = policy[example]
    example_runs = {arm: episodes[example, arm] for arm in (best, known, "OR")}
    rng = Random(1209)
    values = []
    differences = [b[1] - o[1] for b, o in zip(example_runs[best], example_runs["OR"])]
    for _ in range(5000):
        values.append(mean(rng.choices(differences, k=len(differences))))
    values.sort()
    output["example_8_0.1_qwen_50"] = {"best": best, "known": known, "gap_mean_ms": mean(differences),
                                       "interval_95_ms": [values[125], values[4874]],
                                       "worst_sit_ms": {arm: mean(v[1] for v in group)
                                                        for arm, group in example_runs.items()}}
    output["detour_range_ms"] = [
        min((1000 / config["models"][cell[2]]["decode_tps"]) + ue[2]
            for (cell, arm, _), data in runs.items() if arm == "P0" for ue in data.values()),
        max((1000 / config["models"][cell[2]]["decode_tps"]) + ue[2]
            for (cell, arm, _), data in runs.items() if arm == "P0" for ue in data.values()),
    ]
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

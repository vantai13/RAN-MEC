"""Summaries of matched mechanisms, oracle gaps and seed-block uncertainty."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path
import random
from statistics import mean


def read(folder, name):
    with (folder / name).open(newline="") as source:
        yield from csv.DictReader(source)


def write(folder, name, rows):
    if rows:
        with (folder / name).open("w", newline="") as output:
            writer = csv.DictWriter(output, tuple(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def scope(region):
    return "main_carmap" if region == "sourced_profiles" else "sensitivity"


def mechanism(folder):
    group = defaultdict(list)
    for row in read(folder, "mechanism.csv"):
        group[scope(row["region"]), row["split"], row["window_ms"],
              row["penalty"], row["policy"], row["gate"]].append(row)
    rows = []
    for (where, split, window, penalty, policy, gate), data in group.items():
        fields = ("l4_advantage_correct_frames", "l4_advantage_correct_blocking_ms",
                  "l4_wrong_mb", "wrong_mb_avoided", "wrong_inter_edge_mb_avoided",
                  "correct_frames_lost", "correct_rival_frames_lost",
                  "wrong_frames_lost", "wrong_rival_frames_lost", "wrong_blocking_change_ms")
        rows.append(dict(scope=where, split=split, window_ms=window, penalty=penalty,
                         policy=policy, gate=gate, handovers=len(data),
                         **{field: mean(float(row[field]) for row in data) for field in fields}))
    return rows


def oracle(folder):
    if not (folder / "oracle_pairs.csv").exists():
        return []
    group = defaultdict(list)
    for row in read(folder, "oracle_pairs.csv"):
        group[scope(row["region"]), row["split"], row["window_ms"],
              row["penalty"], row["oracle"]].append(row)
    rows = []
    for (where, split, window, penalty, kind), data in group.items():
        n = len(data) // 2
        fields = ("t_met", "m2_met", "oracle_met", "oracle_upper_bound", "offered")
        values = {field: sum(float(r[field]) * float(r["weight"]) for r in data) / n for field in fields}
        rows.append(dict(scope=where, split=split, window_ms=window, penalty=penalty,
                         oracle=kind, cells=len({r["cell"] for r in data}), handovers=n,
                         **values, m2_gap=values["oracle_met"] - values["m2_met"],
                         t_gap=values["oracle_met"] - values["t_met"]))
    return rows


def percentile(sorted_values, fraction):
    position = (len(sorted_values) - 1) * fraction
    low = int(position)
    high = min(low + 1, len(sorted_values) - 1)
    return sorted_values[low] + (position - low) * (sorted_values[high] - sorted_values[low])


def paired_bootstrap(folder, penalty):
    lookup = {}
    for row in read(folder, "cell_scores.csv"):
        if row["split"] == "explore":
            lookup[row["cell"]] = ("main_carmap" if row["cell"].startswith("main_carmap")
                                   else "sensitivity")
    grouped = defaultdict(lambda: defaultdict(float))
    complete = defaultdict(set)
    for row in read(folder, "episode_scores.csv"):
        if row["split"] != "explore" or row["penalty"] != penalty:
            continue
        if row["policy"] not in ("M2", "T", "T_lambda"):
            continue
        seed = int(row["seed"])
        key = lookup[row["cell"]], row["window_ms"], seed, row["policy"]
        for metric in ("met", "inter_edge_mb", "wrong_mb", "blocking_ms", "rival_met"):
            grouped[key][metric] += float(row[metric] or 0) * float(row["weight"])
        complete[key].add(row["cell"])
    result = []
    rng = random.Random(4517)
    for where in sorted(set(lookup.values())):
        for window in ("100", "200"):
            seeds = sorted({key[2] for key in grouped if key[:2] == (where, window)})
            n = sum(region == where for region in lookup.values())
            if len(seeds) < 2:
                continue
            for baseline in ("T", "T_lambda"):
                for metric in ("met", "inter_edge_mb", "wrong_mb", "blocking_ms", "rival_met"):
                    blocks = []
                    for seed in seeds:
                        method_key, base_key = ((where, window, seed, name) for name in ("M2", baseline))
                        if len(complete[method_key]) != n or complete[method_key] != complete[base_key]:
                            raise ValueError("Incomplete paired seed block")
                        blocks.append((grouped[method_key][metric] - grouped[base_key][metric]) / n)
                    samples = sorted(mean(rng.choices(blocks, k=len(blocks))) for _ in range(10000))
                    result.append(dict(scope=where, window_ms=window, penalty=penalty, baseline=baseline,
                                       metric=metric, cells=n, seeds=len(seeds), handovers=n * len(seeds),
                                       method_minus_baseline=mean(blocks), ci95_low=percentile(samples, .025),
                                       ci95_high=percentile(samples, .975)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scores", type=Path)
    parser.add_argument("--penalty", required=True)
    args = parser.parse_args()
    write(args.scores, "mechanism_summary.csv", mechanism(args.scores))
    write(args.scores, "oracle_summary.csv", oracle(args.scores))
    write(args.scores, "paired_ci.csv", paired_bootstrap(args.scores, args.penalty))


if __name__ == "__main__":
    main()

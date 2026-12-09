"""Summarize paired scores by seed, retaining dependence across cells."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path
from random import Random


def scopes(row):
    groups = [row["region"], "all"]
    if row["region"] != "sourced_profiles":
        groups.append("all_sensitivity")
        if "_b1_" in row["cell"]:
            groups.append("sensitivity_1_gbps")
    elif row["profile"] == "carmap54":
        groups.append("main_largest_state")
    if row["profile"] == "sim100":
        groups.append("sim100")
    if row["panel"] == "radio_stress":
        groups.append("radio_stress")
    if row.get("oracle_scope") == "True":
        groups.append("oracle_cells")
    return groups


def boot_interval(totals):
    random = Random(20261209)
    estimates = []
    for _ in range(5000):
        draw = random.choices(totals, k=len(totals))
        estimates.append(sum(row[0] for row in draw) / sum(row[1] for row in draw))
    estimates.sort()
    return estimates[124], estimates[4874]


def summarize(path, method, baseline):
    by_episode = defaultdict(dict)
    with path.open() as source:
        for row in csv.DictReader(source):
            if row["policy"] in (method, baseline):
                key = tuple(row[k] for k in ("split", "p", "window_ms", "cell", "seed", "branch"))
                by_episode[key][row["policy"]] = row
    by_seed = defaultdict(lambda: defaultdict(list))
    for (split, p, w, cell, seed, branch), rows in by_episode.items():
        if method not in rows or baseline not in rows:
            continue
        h, t = rows[method], rows[baseline]
        differences = [float(h[k] or 0) - float(t[k] or 0)
                       for k in ("met", "wrong_mb", "inter_edge_mb", "blocking_ms")]
        for group in scopes(h):
            for label, scale in ((branch, 1.), ("weighted", float(h["weight"]))):
                by_seed[group, split, p, w, label][seed].append(
                    tuple(scale * v for v in (differences[0], 1., float(h["offered"]), *differences[1:]))
                )

    for key, seeds in sorted(by_seed.items()):
        totals = [tuple(map(sum, zip(*values, strict=True))) for values in seeds.values()]
        delta, n, offered, wrong, inter, blocking = map(sum, zip(*totals, strict=True))
        seed_mean = [values[0] / values[1] for values in totals]
        lo, hi = boot_interval(totals) if key[1] == "evaluation" and len(seeds) >= 5 else (None, None)
        yield (*key, method, baseline, len(seeds), round(n), round(offered), delta,
               delta/n, min(seed_mean), max(seed_mean), lo, hi, wrong/n, inter/n, blocking/n)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episodes", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--method", default="H")
    parser.add_argument("--baseline", default="T")
    args = parser.parse_args()
    with args.output.open("x", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("region", "split", "p", "window_ms", "branch", "method", "baseline",
                         "seed_clusters", "handovers", "offered", "frame_delta",
                         "delta_frames_per_ho", "paired_seed_min", "paired_seed_max",
                         "bootstrap_low", "bootstrap_high", "wrong_mb_delta_per_ho",
                         "inter_edge_mb_delta_per_ho", "blocking_ms_delta_per_ho"))
        writer.writerows(summarize(args.episodes, args.method, args.baseline))


if __name__ == "__main__":
    main()

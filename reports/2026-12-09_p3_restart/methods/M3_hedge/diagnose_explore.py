"""Decompose H–T into the selected base and its wrong-branch continuation."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path

from summarize_pairs import scopes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episodes", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    episodes = defaultdict(dict)
    with args.episodes.open() as source:
        for row in csv.DictReader(source):
            policy = row["policy"]
            if row["split"] != "evaluation" or (policy not in ("H", "T") and not policy.startswith("H-")):
                continue
            key = tuple(row[k] for k in ("p", "cell", "seed", "window_ms", "branch"))
            episodes[key][policy] = row
    groups = defaultdict(list)
    for (p, cell, seed, window, branch), values in episodes.items():
        h, t = values["H"], values["T"]
        arm = h["choice"].split("-")[1]
        prefix = f"H-{arm}-"
        base = values[prefix + "base"]
        suffix_rows = [values[prefix + mode] for mode in ("cold", "stay", "pre1", "pre2", "pre3")]
        best_fixing_prefix = max(float(r["met"]) for r in suffix_rows)
        if branch == "correct":
            assert h["met"] == base["met"]
        for group in scopes(h):
            for label, scale in ((branch, 1.), ("weighted", float(h["weight"]))):
                groups[group, p, window, label].append((
                    scale, scale * float(h["offered"]), scale * float(t["met"]),
                    scale * float(base["met"]), scale * float(h["met"]), scale * best_fixing_prefix,
                ))
    with args.output.open("x", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("group", "p", "window_ms", "branch", "handovers", "offered", "t_met",
                         "selected_base_met", "h_met", "hindsight_fixed_prefix_met",
                         "base_minus_t_per_ho", "h_minus_base_per_ho", "hindsight_minus_h_per_ho"))
        for key, records in sorted(groups.items()):
            n, offered, t, base, h, upper = map(sum, zip(*records, strict=True))
            writer.writerow((*key, round(n), round(offered), t, base, h, upper,
                             (base-t)/n, (h-base)/n, (upper-h)/n))


if __name__ == "__main__":
    main()

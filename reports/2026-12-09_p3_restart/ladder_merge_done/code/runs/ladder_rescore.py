"""Recompute FIX3 cell summaries from saved candidate and oracle outcomes."""

import argparse
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path

from p3m.ladder import BRANCHES, LadderCell, PILOT_SEEDS, TEST_SEEDS, TRAIN_SEEDS
from p3m.mobility import COHORT_W
from runs.ladder import ORACLE_KINDS, REPLAY_OPTIONS, score_cell, tune


def read_cell(path):
    candidates = defaultdict(dict)
    oracle = defaultdict(dict)
    original = None
    with gzip.open(path, "rt") as source:
        header = json.loads(next(source))
        if header["kind"] != "cell":
            raise ValueError(f"Missing cell header: {path}")
        for line in source:
            row = json.loads(line)
            if row["kind"] == "tuned":
                original = {arm: (key[0], tuple(key[1])) for arm, key in row["configurations"].items()}
            if row["kind"] == "candidate":
                if "branch" not in row:
                    raise ValueError("Use the matching FIX2 or v1 snapshot rescorer for single-hint raw")
                key = row["arm"], tuple(row["knobs"])
                candidates[row["seed"], row["branch"]][row["window_ms"], key] = row
            if row["kind"] in ORACLE_KINDS.values():
                oracle[row["seed"], row["branch"]][row["arm"], row["window_ms"]] = row

    def episode(seed):
        return {branch: {key: tuple(candidates[seed, branch][window, key] for window in COHORT_W)
                         for key in REPLAY_OPTIONS} for branch in BRANCHES}

    cell = LadderCell(**header["configuration"])
    if cell.region != header["region"]:
        raise ValueError(f"Raw region does not match validated manifest: {path}")
    tuned = tune([episode(seed) for seed in TRAIN_SEEDS], cell.accuracy)
    split = next(iter(next(iter(oracle.values())).values()))["split"]
    seeds = PILOT_SEEDS if split == "pilot" else TEST_SEEDS
    values, oracles = [], []
    for seed in seeds:
        scores = episode(seed)
        selected = {}
        for branch in BRANCHES:
            reference = scores[branch][tuned["L1"]]
            for outcomes in scores[branch].values():
                for row, baseline in zip(outcomes, reference, strict=True):
                    row["rival_reference_met"] = baseline["rival_met"]
            selected[branch] = {}
            for name in ORACLE_KINDS:
                selected[branch][name] = []
                for window, baseline in zip(COHORT_W, reference, strict=True):
                    row = oracle[seed, branch][name, window]
                    row["rival_reference_met"] = baseline["rival_met"]
                    selected[branch][name].append((row["choice"], row))
        values.append(scores)
        oracles.append(selected)
    changed = [arm for arm in tuned if tuned[arm] != original[arm]]
    return cell, split, tuned, values, oracles, changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir()
    buckets = defaultdict(list)
    with (args.source / "timing.csv").open() as source:
        cells = list(csv.DictReader(source))
    changed_cells = 0
    for record in cells:
        cell, split, tuned, values, oracles, changed = read_cell(
            args.source / "raw" / f"{record['cell']}.jsonl.gz")
        rows, headroom, blocking = score_cell(cell, split, tuned, values, oracles)
        suffix = "main" if cell.region == "sourced_profiles" else "sensitivity"
        buckets[f"summary_{suffix}"].extend(rows)
        buckets[f"headroom_{suffix}"].extend(headroom)
        buckets["episode_blocking"].extend(blocking)
        print(f"{record['cell']} train_choice_changes={','.join(changed) or 'none'}")
        changed_cells += bool(changed)
    for filename, rows in buckets.items():
        with (args.output / f"{filename}.csv").open("x", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=tuple(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print(f"RESCORE_EXIT cells={len(cells)} train_cells_changed={changed_cells}")


if __name__ == "__main__":
    main()

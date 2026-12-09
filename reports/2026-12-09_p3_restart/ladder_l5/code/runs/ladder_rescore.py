"""Apply the current shared tie-break rule to saved pilot candidate outcomes."""

import argparse
from collections import defaultdict
import csv
import gzip
import json
from pathlib import Path

from p3m.ladder import LadderCell, PILOT_SEEDS, TRAIN_SEEDS
from p3m.mobility import COHORT_W
from runs.ladder import OPTIONS, score_cell, tune


def read_cell(path):
    candidates = defaultdict(dict)
    oracle = {kind: defaultdict(dict) for kind in ("oracle", "copy_oracle")}
    original = None
    with gzip.open(path, "rt") as source:
        header = json.loads(next(source))
        assert header["kind"] == "cell"
        for line in source:
            row = json.loads(line)
            if row["kind"] == "tuned":
                original = {arm: (key[0], tuple(key[1]))
                            for arm, key in row["configurations"].items()}
            if row["kind"] == "candidate":
                key = row["arm"], tuple(row["knobs"])
                candidates[row["seed"]][row["window_ms"], key] = row
            if row["kind"] in oracle:
                oracle[row["kind"]][row["seed"]][row["window_ms"]] = row

    def episode(seed):
        return {key: tuple(candidates[seed][window, key] for window in COHORT_W)
                for key in OPTIONS}

    tuned = tune([episode(seed) for seed in TRAIN_SEEDS])
    values, oracles = [], []
    for seed in PILOT_SEEDS:
        scores = episode(seed)
        reference = scores[tuned["L1"]]
        for outcomes in scores.values():
            for index, row in enumerate(outcomes):
                row["rival_reference_met"] = reference[index]["rival_met"]
        winners = []
        for records in oracle.values():
            picks = []
            for index, window in enumerate(COHORT_W):
                row = records[seed][window]
                row["rival_reference_met"] = reference[index]["rival_met"]
                picks.append((row["choice"], row))
            winners.append(picks)
        values.append(scores)
        oracles.append(winners)
    changed = [arm for arm in tuned if tuned[arm] != original[arm]]
    return header, tuned, values, oracles, changed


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
        header, tuned, values, oracles, changed = read_cell(
            args.source / "raw" / f"{record['cell']}.jsonl.gz")
        cell = LadderCell(**header["configuration"])
        rows, headroom = score_cell(cell, "pilot", tuned, values, oracles)
        suffix = "main" if cell.panel == "main" else "sensitivity"
        buckets[f"summary_{suffix}"].extend(rows)
        buckets[f"headroom_{suffix}"].extend(headroom)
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

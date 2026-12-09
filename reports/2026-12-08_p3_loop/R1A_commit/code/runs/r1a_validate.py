"""Check paired cohorts and oracle inequalities directly in final raw CSVs."""

import argparse
import csv
from collections import defaultdict
from math import isclose
from pathlib import Path


def validate(directory):
    with (directory / "manifest.csv").open(newline="") as stream:
        manifest = list(csv.DictReader(stream))
    assert {p.stem for p in directory.glob("*.csv")} == {"manifest", *(c["cell"] for c in manifest)}
    count = pairs = 0
    for cell in manifest:
        seeds = defaultdict(set)
        groups = defaultdict(list)
        controls = {}
        weights = {}
        with (directory / f"{cell['cell']}.csv").open(newline="") as stream:
            for row in csv.DictReader(stream):
                assert row["cell"] == cell["cell"] and row["clock"] == cell["clock"]
                assert row["engine"] == cell["engine"] and 0 <= float(row["wait_ms"]) <= int(cell["limit"])
                met, offered, control, loss = [int(row[field]) for field in ("met", "offered", "control", "loss")]
                assert 0 <= min(met, control) <= max(met, control) <= offered
                assert loss == control - met and isclose(float(row["loss_pp"]), 100 * loss / offered, abs_tol=1e-9)
                seed, window = int(row["seed"]), row["window_ms"]
                assert weights.setdefault(window, row["weight"]) == row["weight"]
                seeds[row["split"]].add(seed)
                if row["split"] == "test":
                    group = seed, window
                    groups[group].append(row)
                    cohort = (*group, row["commit_slot"])
                    metric = tuple(row[k] for k in ("control", "offered", "competitor_control", "competitor_offered"))
                    assert controls.setdefault(cohort, metric) == metric
                count += 1
        assert seeds == {"train": set(range(18000, 18010)), "test": set(range(28000, 28010))}
        assert len(groups) == 20
        for group in groups.values():
            for policy in ("B0", "B1", "B2", "B3", "M1", "M2", "M3", "M4"):
                assert sum(r["selected"] == "1" and r["policy"] == policy for r in group) == 1
            for method in ("M1", "M2", "M3", "M4"):
                assert sum(method in r["baseline_for"].split("|") for r in group) == 1
            oracle = {r["policy"]: int(r["loss"]) for r in group if r["policy"].startswith("OR")}
            assert {"OR", "OR_overlap"} <= oracle.keys()
            for row in group:
                if not row["policy"].startswith("OR"):
                    key = "OR_overlap" if float(row["overlap_ms"]) else "OR"
                    assert int(row["loss"]) >= oracle[key]
                    pairs += 1
    print(f"{directory.name}: cells={len(manifest)} raw_rows={count} action_oracle_pairs={pairs} exit=0")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("raw", type=Path, nargs="+")
    args = parser.parse_args()
    for directory in args.raw:
        validate(directory)


if __name__ == "__main__":
    main()

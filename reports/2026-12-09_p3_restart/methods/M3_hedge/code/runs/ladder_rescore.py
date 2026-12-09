"""Validate the manifest and raw replay before recomputing ladder summaries."""

import argparse
from collections import defaultdict
import csv
from dataclasses import asdict
import gzip
from itertools import product
import json
from pathlib import Path

from p3m.ladder import BRANCHES, LadderCell, PILOT_SEEDS, TEST_SEEDS, TRAIN_SEEDS, V5_REPLAY_OPTIONS
from p3m.mobility import COHORT_W
from runs.ladder import INPUT_SCALES, ORACLE_KINDS, REPLAY_OPTIONS, cell_id, label, score_cell, tune


def require_keys(found, expected, context):
    actual = set(found)
    expected = set(expected)
    missing, extra = expected - actual, actual - expected
    if missing or extra:
        raise ValueError(f"{context}: missing {len(missing)} {sorted(missing)[:3]}, "
                         f"unexpected {len(extra)} {sorted(extra)[:3]}")


def manifest_cells(source):
    with (source / "grid.csv").open() as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError(f"Empty manifest: {source / 'grid.csv'}")
    records = {row["cell"]: row for row in rows}
    if len(records) != len(rows):
        raise ValueError(f"Duplicate cell in manifest: {source / 'grid.csv'}")
    raw = {path.name.removesuffix(".jsonl.gz"): path for path in (source / "raw").glob("*.jsonl.gz")}
    require_keys(raw, records, "raw cells versus grid.csv")
    return [(record, raw[name]) for name, record in records.items()]


def record_key(row):
    kind = row["kind"]
    if kind == "tuned":
        return ()
    key = row["split"], row["seed"]
    if kind == "episode":
        return key
    key += (row["branch"],)
    if kind in ("branch", "sanity", "extended_sanity"):
        return key
    key += (row["window_ms"],)
    if kind == "candidate":
        return (*key, (row["arm"], tuple(row["knobs"])))
    if kind == "input_sensitivity":
        return (*key, row["input_scale"])
    if kind in ORACLE_KINDS.values():
        return key
    raise ValueError(f"Unknown raw kind {kind!r}")


def read_cell(path, manifest=None):
    records = defaultdict(dict)
    with gzip.open(path, "rt") as source:
        header = json.loads(next(source))
        if header["kind"] != "cell" or header.get("schema") not in (5, 6):
            raise ValueError(f"Missing supported cell header: {path}")
        options = V5_REPLAY_OPTIONS if header["schema"] == 5 else REPLAY_OPTIONS
        for line in source:
            row = json.loads(line)
            key = record_key(row)
            bucket = records[row["kind"]]
            if key in bucket:
                raise ValueError(f"{path.name}: duplicate {row['kind']} {key}")
            bucket[key] = row

    cell = LadderCell(**header["configuration"])
    if (cell_id(cell) != header["cell"] or cell.region != header["region"]
            or path.name != f"{header['cell']}.jsonl.gz"):
        raise ValueError(f"Raw identity does not match cell configuration: {path}")
    if manifest is not None:
        actual = dict(cell=cell_id(cell), region=cell.region, **asdict(cell))
        if {name: str(value) for name, value in actual.items()} != manifest:
            raise ValueError(f"Raw cell configuration differs from manifest: {path}")

    split = header["split"]
    if split not in ("pilot", "test"):
        raise ValueError(f"Invalid evaluation split {split!r} in {path}")
    seeds = PILOT_SEEDS if split == "pilot" else TEST_SEEDS
    train = tuple(product(("train",), TRAIN_SEEDS))
    held_out = tuple(product((split,), seeds))
    episodes = (*train, *held_out)
    branch_keys = [(*ep, branch) for ep, branch in product(episodes, BRANCHES)]
    evaluated_branches = [(*ep, branch) for ep, branch in product(held_out, BRANCHES)]
    windows = [(*key, window) for key, window in product(evaluated_branches, COHORT_W)]
    expectations = {
        "tuned": [()], "episode": episodes, "branch": branch_keys,
        "sanity": evaluated_branches, "extended_sanity": evaluated_branches,
        "candidate": ((*key, w, plan) for key, w, plan in product(branch_keys, COHORT_W, options)),
        "input_sensitivity": ((*key, scale) for key, scale in product(windows, INPUT_SCALES)),
        **dict.fromkeys(ORACLE_KINDS.values(), windows),
    }
    for kind, expected in expectations.items():
        require_keys(records[kind], expected, f"{path.name} {kind}")
    for key, row in records["episode"].items():
        require_keys(row["observations"], (label(option) for option in options),
                     f"{path.name} {key} observations")

    def episode(partition, seed):
        return {branch: {key: tuple(records["candidate"][partition, seed, branch, window, key]
                                   for window in COHORT_W) for key in options} for branch in BRANCHES}

    tuned = tune([episode("train", seed) for seed in TRAIN_SEEDS], cell.accuracy, options)
    original = {arm: (key[0], tuple(key[1]))
                for arm, key in records["tuned"][()]["configurations"].items()}
    require_keys(original, tuned, f"{path.name} tuned arms")
    values, oracles = [], []
    for seed in seeds:
        scores = episode(split, seed)
        selected = {}
        for branch in BRANCHES:
            reference = scores[branch][tuned["L1"]]
            for outcomes in scores[branch].values():
                for row, baseline in zip(outcomes, reference, strict=True):
                    row["rival_reference_met"] = baseline["rival_met"]
            selected[branch] = {}
            for name, kind in ORACLE_KINDS.items():
                selected[branch][name] = []
                for window, baseline in zip(COHORT_W, reference, strict=True):
                    row = records[kind][split, seed, branch, window]
                    if row["arm"] != name:
                        raise ValueError(f"{path.name}: {kind} has invalid arm {row['arm']!r}")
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
    cells = manifest_cells(args.source)
    buckets = defaultdict(list)
    changed_cells = 0
    for record, path in cells:
        cell, split, tuned, values, oracles, changed = read_cell(path, record)
        rows, headroom, blocking = score_cell(cell, split, tuned, values, oracles)
        suffix = "main" if cell.region == "sourced_profiles" else "sensitivity"
        buckets[f"summary_{suffix}"].extend(rows)
        buckets[f"headroom_{suffix}"].extend(headroom)
        buckets["episode_blocking"].extend(blocking)
        print(f"{record['cell']} train_choice_changes={','.join(changed) or 'none'}")
        changed_cells += bool(changed)
    args.output.mkdir()
    for filename, rows in buckets.items():
        with (args.output / f"{filename}.csv").open("x", newline="") as output:
            writer = csv.DictWriter(output, fieldnames=tuple(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    print(f"RESCORE_EXIT cells={len(cells)} train_cells_changed={changed_cells}")


if __name__ == "__main__":
    main()

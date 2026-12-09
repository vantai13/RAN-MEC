"""Check restored summaries and prove that missing raw data are rejected. Codex, L_FIX4."""

import argparse
import csv
import gzip
import json
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory

from runs.ladder_rescore import manifest_cells, read_cell


def compare_rows(replay, rescored):
    filenames = {"episode_blocking.csv"}
    filenames.update(f"{kind}_{partition}.csv" for kind in ("summary", "headroom")
                     for partition in ("main", "sensitivity") if (replay / f"{kind}_{partition}.csv").is_file())
    paths = sorted(rescored.glob("*.csv"))
    assert {path.name for path in paths} == filenames
    for path in paths:
        with path.open() as new, (replay / path.name).open() as original:
            expected = list(csv.DictReader(original))
            actual = list(csv.DictReader(new))
        identity = ("cell", "arm", "branch", "window_ms")
        if path.name == "episode_blocking.csv":
            identity += ("seed",)
        for rows in (expected, actual):
            rows.sort(key=lambda row: tuple(row[k] for k in identity))
        nfields = 0
        for old, now in zip(expected, actual, strict=True):
            assert old.keys() == now.keys()
            for key, saved in old.items():
                reread = now[key]
                if saved != reread:
                    assert isclose(float(saved), float(reread), rel_tol=0, abs_tol=1e-12), (
                        path.name, key, saved, reread)
                nfields += 1
        print(f"CSV PASS {path.name} rows={len(expected)} fields={nfields}")


def expect_missing(run, label):
    try:
        run()
    except ValueError as error:
        assert "missing" in str(error), str(error)
        print(f"MISSING_REJECTED {label} {error}")
    else:
        raise AssertionError(f"Accepted missing {label}")


def corruptions(replay):
    manifest, path = manifest_cells(replay)[0]
    with TemporaryDirectory() as tmpdir:
        sandbox = Path(tmpdir)
        (sandbox / "raw").mkdir()
        (sandbox / "grid.csv").write_bytes((replay / "grid.csv").read_bytes())
        expect_missing(lambda: manifest_cells(sandbox), "cell")
        target = sandbox / path.name
        with gzip.open(path, "rt") as stream:
            lines = [json.loads(line) for line in stream]
        variants = {
            "seed": lambda row: row.get("seed") == 18000,
            "branch": lambda row: row.get("branch") == "wrong" and row.get("seed") == 88100,
            "window": lambda row: row.get("window_ms") == 100 and row.get("seed") == 88101,
        }
        if lines[0].get("schema") == 6:
            variants["deepface_candidate"] = lambda row: (
                row.get("kind") == "candidate" and row["arm"] == "L5-deepface-phase"
                and row["seed"] == 88100 and row["branch"] == "correct" and row["window_ms"] == 200)
        for kind, exclude in variants.items():
            with gzip.open(target, "wt") as stream:
                for row in lines:
                    if not exclude(row):
                        stream.write(json.dumps(row) + "\n")
            expect_missing(lambda: read_cell(target, manifest), kind)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path)
    parser.add_argument("rescored", type=Path)
    args = parser.parse_args()
    compare_rows(args.replay, args.rescored)
    corruptions(args.replay)


if __name__ == "__main__":
    main()

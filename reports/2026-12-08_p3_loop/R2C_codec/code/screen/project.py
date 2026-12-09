"""Project 32-vCPU wall time from the M10 pilot and M9 release stress timing."""

import argparse
from collections import Counter
import json
from pathlib import Path

WORKERS = 32
EFFICIENCY = 0.90


def elapsed(path):
    entry = next(line for line in path.read_text().splitlines() if "Elapsed (wall clock)" in line)
    seconds = 0
    for segment in entry.split("): ", 1)[1].split(":"):
        seconds = seconds * 60 + float(segment)
    return seconds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pilot", required=True, type=Path)
    parser.add_argument("--pytest-log", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--m9-projection", required=True, type=Path)
    args = parser.parse_args()
    pilot = args.pilot
    rows = []
    modes = {split: Counter() for split in ("train", "test")}
    for path in sorted((pilot / "raw").glob("*.json")):
        raw = json.loads(path.read_text())
        rows.append(dict(job=raw["job"], cpu_seconds=raw["cpu_seconds"], wall_seconds=raw["wall_seconds"],
                         peak_rss_kib=raw["peak_rss_kib"], raw_bytes=path.stat().st_size,
                         train_seeds=len(raw["training"]), test_seeds=len(raw["seeds"])))
        for split in modes:
            seeds = raw["training"] if split == "train" else raw["seeds"]
            for seed in seeds:
                branches = seed["oracle"] if split == "train" else {
                    name: arm["oracle"] for name, arm in seed["arms"].items()}
                modes[split].update(point["mode"] for branch in branches.values()
                                    for window in branch.values() for point in window.values())
    assert len(rows) == 4 and all(row["train_seeds"] == row["test_seeds"] == 10 for row in rows)
    serial = sum(elapsed(pilot / log) for log in ("own_aggregate.log", "aggregate.log", "g4_oracle.log"))
    tests = elapsed(args.pytest_log)
    peak_rss = max(row["peak_rss_kib"] for row in rows)
    peak_raw = max(row["raw_bytes"] for row in rows)
    prior_rows = json.loads(args.m9_projection.read_text())["pilot_cells"]
    prior_release = max((row for row in prior_rows if row["job"]["clock"] == "release"),
                        key=lambda row: row["cpu_seconds"])
    assert prior_release["train_seeds"] == prior_release["test_seeds"] == 10
    cpu_per_cell_20_seeds = max(row["cpu_seconds"] for row in [*rows, prior_release])
    result = dict(worker_count=WORKERS, assumed_parallel_efficiency=EFFICIENCY,
                  pilot_wall_seconds=elapsed(pilot / "pilot.log"),
                  pilot_total_cpu_seconds=sum(row["cpu_seconds"] for row in rows),
                  pilot_serial_scoring_seconds=serial, full_pytest_seconds=tests,
                  peak_worker_rss_kib=peak_rss,
                  pilot_oracle_points=modes, pilot_cells=rows, m9_release_stress=prior_release)
    manifest = [json.loads(line) for line in args.manifest.read_text().splitlines()]
    assert all(not entry["pilot"] and len(entry["seeds"]) == 6 for entry in manifest)
    cells = len(manifest)
    cpu_seconds = cpu_per_cell_20_seeds * cells * 6 / 10
    run_minutes = cpu_seconds / (WORKERS * EFFICIENCY * 60)
    scoring_minutes = serial * cells / len(rows) / 60
    result["projection"] = dict(cell_count=cells, cells_by_clock=Counter(m["job"]["clock"] for m in manifest),
                                cpu_seconds=cpu_seconds, run_minutes=run_minutes,
                                scoring_minutes=scoring_minutes,
                                total_minutes=run_minutes + scoring_minutes + tests / 60,
                                peak_raw_cell_bytes=max(peak_raw, prior_release["raw_bytes"]),
                                raw_gib=cells * max(peak_raw, prior_release["raw_bytes"]) / 2**30)
    result["peak_32_workers_gib"] = max(peak_rss, prior_release["peak_rss_kib"]) * WORKERS / 2**20
    (pilot / "projection.json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"6+6 seeds: {cells} cells, {result['projection']['total_minutes']:.2f} min")


if __name__ == "__main__":
    main()

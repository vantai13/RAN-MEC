"""Project 32-vCPU wall time from the recorded six-cell pilot."""

import argparse
from collections import Counter
import json
from pathlib import Path

WORKERS = 32
EFFICIENCY = 0.90
BUDGET_MINUTES = 120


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
    assert len(rows) == 6 and all(row["train_seeds"] == row["test_seeds"] == 10 for row in rows)
    serial = sum(elapsed(pilot / log) for log in ("own_aggregate.log", "aggregate.log", "g4_oracle.log"))
    tests = elapsed(args.pytest_log)
    peak_rss = max(row["peak_rss_kib"] for row in rows)
    peak_raw = max(row["raw_bytes"] for row in rows)
    result = dict(worker_count=WORKERS, assumed_parallel_efficiency=EFFICIENCY, budget_minutes=BUDGET_MINUTES,
                  pilot_wall_seconds=elapsed(pilot / "pilot.log"),
                  pilot_total_cpu_seconds=sum(row["cpu_seconds"] for row in rows),
                  pilot_serial_scoring_seconds=serial, full_pytest_seconds=tests,
                  peak_worker_rss_kib=peak_rss, peak_32_workers_gib=peak_rss * WORKERS / 2**20,
                  pilot_oracle_points=modes, pilot_cells=rows, projections={})
    for n in (6, 5):
        manifest = [json.loads(line) for line in (pilot / f"production_manifest_{n}.jsonl").read_text().splitlines()]
        assert all(not entry["pilot"] and len(entry["seeds"]) == n for entry in manifest)
        cells = len(manifest)
        cpu_seconds = max(row["cpu_seconds"] for row in rows) * cells * n / 10
        run_minutes = cpu_seconds / (WORKERS * EFFICIENCY * 60)
        scoring_minutes = serial * cells / len(rows) / 60
        result["projections"][n] = dict(cell_count=cells, cpu_seconds=cpu_seconds, run_minutes=run_minutes,
                                        scoring_minutes=scoring_minutes,
                                        total_minutes=run_minutes + scoring_minutes + tests / 60,
                                        peak_pilot_raw_cell_bytes=peak_raw, raw_gib=cells * peak_raw / 2**30)
    result["chosen_seeds"] = next((n for n in (6, 5)
                                   if result["projections"][n]["total_minutes"] <= BUDGET_MINUTES), None)
    (pilot / "projection.json").write_text(json.dumps(result, indent=2) + "\n")
    for n, estimate in result["projections"].items():
        print(f"{n}+{n} seeds: {estimate['cell_count']} cells, {estimate['total_minutes']:.2f} min")
    print(f"Chosen cohort: {result['chosen_seeds']}")


if __name__ == "__main__":
    main()

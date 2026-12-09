"""Recompute pilot totals and an episode-time projection from saved results."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import json
from pathlib import Path
from statistics import mean

from runs.ladder import design


def read_raw(paths):
    samples = defaultdict(lambda: defaultdict(list))
    oracle = Counter()
    selected_hints = Counter()
    for path in paths:
        with gzip.open(path, "rt") as file:
            header = json.loads(next(file))
            region = header["region"]
            assert header["kind"] == "cell"
            for line in file:
                row = json.loads(line)
                if row["kind"] == "episode":
                    samples[region][row["split"]].append(row["cpu_s"])
                    if row["split"] == "pilot":
                        selected_hints["correct_nominal_hint" if row["hint_correct"]
                                       else "wrong_nominal_hint"] += 1
                        selected_hints["attainable_episodes"] += row["attainable"]
                if row["kind"] == "sanity":
                    oracle["episodes"] += 1
                    assert row["minimum_margin"] >= 0
                    for name in ("menu", "scored", "pruned", "comparisons"):
                        oracle[name] += row[name]
    return samples, oracle, selected_hints


def aggregate(rows):
    by_arm = defaultdict(list)
    for row in rows:
        if row["status"] == "OK":
            by_arm[row["window_ms"], row["arm"]].append(row)
    out = {}
    for (window, arm), members in by_arm.items():
        count = sum(int(row["episodes"]) for row in members)
        met = sum(int(row["met"]) for row in members)
        offered = sum(int(row["offered"]) for row in members)
        out.setdefault(window, {})[arm] = dict(
            met=met, offered=offered, episodes=count, met_per_ho=met/count,
            misses=offered-met, miss_share=1-met/offered,
            blocking_ms=mean(float(r["blocking_ms"]) for r in members)
                          if all(r["blocking_ms"] for r in members) else None,
            early_freeze_ms=mean(float(r["early_freeze_ms"]) for r in members),
            inter_edge_mb=mean(float(r["inter_edge_mb"]) for r in members),
            wrong_mb=mean(float(r["wrong_mb"]) for r in members),
            rival_met=sum(int(r["rival_met"]) for r in members),
            rival_offered=sum(int(r["rival_offered"]) for r in members),
            rival_loss_pp=mean(float(r["rival_loss_pp"]) for r in members),
            rlf_count=sum(int(r["rlf_count"]) for r in members),
            oracle_gap_frames=mean(float(r["oracle_gap_frames"]) for r in members),
        )
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot", type=Path)
    parser.add_argument("--summaries", type=Path)
    args = parser.parse_args()
    summaries = args.summaries or args.pilot
    samples, oracle, hints = read_raw(sorted((args.pilot / "raw").glob("*.jsonl.gz")))
    result = dict(oracle=dict(oracle), nominal_hints=dict(hints), by_region={})
    regions = Counter(cell.region for cell in design())
    projection = {}
    for suffix, region in (("main", "sourced_profiles"), ("sensitivity", "extended_sensitivity")):
        with (summaries / f"summary_{suffix}.csv").open() as source:
            result["by_region"][suffix] = aggregate(csv.DictReader(source))
        with (summaries / f"headroom_{suffix}.csv").open() as source:
            result["by_region"][f"headroom_{suffix}"] = aggregate(csv.DictReader(source))
        train, evaluation = samples[region]["train"], samples[region]["pilot"]
        projection[region] = dict(cells=regions[region],
                                  mean_train_cpu_s=mean(train), mean_heldout_cpu_s=mean(evaluation),
                                  sample_train=len(train), sample_heldout=len(evaluation),
                                  maximum_train_cpu_s=max(train), maximum_heldout_cpu_s=max(evaluation),
                                  cpu_s=regions[region] * (10 * mean(train) + 20 * mean(evaluation)))
    result["projection"] = projection
    result["projected_cpu_s"] = sum(value["cpu_s"] for value in projection.values())
    with (args.pilot / "timing.csv").open() as source:
        timing = list(csv.DictReader(source))
    result["timing"] = dict(cells=len(timing), total_worker_cpu_s=sum(float(r["cpu_s"]) for r in timing),
                            slowest_cell=max(timing, key=lambda r: float(r["wall_s"])))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

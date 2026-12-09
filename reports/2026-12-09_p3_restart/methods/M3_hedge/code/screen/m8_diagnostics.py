"""Export G4 frame counts at each solved oracle point and size the M8 run."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path

from aggregate import design_columns, floor_targets, read_records
from screen import CASES, G4_TAGS


def oracle_tag_rows(record):
    """Count outcomes at all saved targets, including equal-met sensitivity."""
    if record["job"]["generator"] != "G4":
        return
    context = design_columns(record)
    for seed in record["seeds"]:
        tags = seed["g4_tags"]
        for ms, (lower, upper) in record["windows"].items():
            targets = floor_targets(seed, record["selection"][ms], ms, (lower, upper))
            for case in CASES:
                arm = seed["arms"][case]
                for target, point in arm["oracle"][ms].items():
                    if int(target) not in targets:
                        continue
                    frames = [frame for frame in arm["policies"][point["witness_policy"]]["frames"]
                              if frame["ue"] == 0 and lower <= frame["release"] <= upper]
                    offered = Counter(tags[str(frame["frame"])] for frame in frames)
                    witness = Counter(tags[str(frame["frame"])] for frame in frames if frame["met"])
                    ids = point["protected_met_frames"]
                    oracle = Counter(tags[str(frame_id)] for frame_id in ids) if ids is not None else None
                    floors = seed["competitor_floors"][ms]
                    common = " ".join(name for name, count in floors.items() if count == int(target))
                    for tag in G4_TAGS:
                        if offered[tag]:
                            yield dict(**context, seed=seed["seed"], window_ms=int(ms), case=case, target=int(target),
                                       common_floors=common, oracle_mode=point["mode"], tag=tag, offered=offered[tag],
                                       witness_policy=point["witness_policy"], witness_met=witness[tag],
                                       oracle_met=oracle[tag] if oracle is not None else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--project-manifest", type=Path, help="Write a 32-vCPU projection using this production grid")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    stats = []
    modes = Counter()
    tag_count = 0
    with (args.out / "screen_g4_oracle_points.csv").open("w", newline="") as handle:
        writer = None
        for record in read_records(args.raw, args.manifest):
            if args.project_manifest:
                stats.append(dict(**design_columns(record), **{key: record[key]
                                  for key in ("cpu_seconds", "wall_seconds", "peak_rss_kib")},
                                  seed_count=len(record["seeds"])))
                modes.update(point["mode"] for seed in record["seeds"] for arm in seed["arms"].values()
                             for points in arm["oracle"].values() for point in points.values())
            for row in oracle_tag_rows(record):
                if writer is None:
                    writer = csv.DictWriter(handle, fieldnames=list(row))
                    writer.writeheader()
                writer.writerow(row)
                tag_count += 1
    if args.project_manifest:
        manifest = [json.loads(line) for line in args.project_manifest.read_text().splitlines() if line.strip()]
        seeds = {len(row["seeds"]) for row in manifest}
        pilot_seeds = {row["seed_count"] for row in stats}
        if len(seeds) != 1 or len(pilot_seeds) != 1 or any(row["pilot"] for row in manifest):
            raise ValueError("Expected fixed-size production and pilot cohorts")
        cells, workers, efficiency = len(manifest), 32, 0.90
        cpu = max(row["cpu_seconds"] for row in stats) * cells * (next(iter(seeds)) / next(iter(pilot_seeds)))
        peak_rss = max(row["peak_rss_kib"] for row in stats)
        size = max(path.stat().st_size for path in args.raw.rglob("*.json"))
        projection = dict(cells=cells, train_seeds=next(iter(seeds)), test_seeds=next(iter(seeds)), workers=workers,
                          assumed_parallel_efficiency=efficiency, cpu_seconds=cpu,
                          wall_minutes=cpu / (workers * efficiency * 60),
                          max_worker_peak_rss_kib=peak_rss, combined_worker_peak_rss_gib=workers * peak_rss / 2**20,
                          max_pilot_raw_bytes=size, projected_raw_gib_at_pilot_max= (cells * size) / 2**30,
                          pilot_worker_cpu_seconds=sum(row["cpu_seconds"] for row in stats),
                          oracle_modes=modes, pilot=stats)
        (args.out / "projection.json").write_text(json.dumps(projection, indent=2) + "\n")
    print(f"{tag_count} G4 oracle-point tag rows")


if __name__ == "__main__":
    main()

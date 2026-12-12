"""Check the archived EdgeBOL release and summarize a fixed paired subset."""

import csv
import json
import math
import statistics
import sys
from pathlib import Path


def configuration(row):
    return (
        row["gpu_platform"].strip(),
        int(row["BW"]),
        int(row["img_resolution"]),
        float(row["airtime_ratio"]),
        int(row["gpu_power"]),
    )


def load_summary(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    mapping = {configuration(row): row for row in rows}
    if len(rows) != len(mapping):
        raise ValueError("Duplicate configuration in aggregate CSV")
    return mapping


def main():
    data_dir, output_path = map(Path, sys.argv[1:])
    source_summary = load_summary(data_dir / "ai_edge_dataset.csv")
    target = {0.2, 1.0}
    limits = {100, 280}
    selected = {}
    checked = set()
    paired_ids = None
    missing_pairs = 0

    with (data_dir / "ai_edge_dataset_all.csv").open(newline="", encoding="utf-8") as stream:
        for line_number, row in enumerate(csv.DictReader(stream), start=2):
            config = configuration(row)
            if config in checked:
                raise ValueError(f"Duplicate configuration at CSV line {line_number}")
            checked.add(config)

            ids = json.loads(row["im_ids"])
            end_to_end = json.loads(row["end2end_delay"].replace("nan", "NaN"))
            gpu = json.loads(row["gpu_delay"].replace("nan", "NaN"))
            if len(ids) != 150 or len(set(ids)) != 150 or len(end_to_end) != 150 or len(gpu) != 150:
                raise ValueError(f"Unexpected image portfolio at CSV line {line_number}")
            valid_pairs = []
            for image, total_time, gpu_time in zip(ids, end_to_end, gpu):
                if math.isnan(total_time) and math.isnan(gpu_time):
                    missing_pairs += 1
                    continue
                valid_pairs.append((image, total_time, gpu_time))
            valid_ids, end_to_end, gpu = map(list, zip(*valid_pairs))
            if any(not 0 <= gpu_time <= total_time for total_time, gpu_time in zip(end_to_end, gpu)):
                raise ValueError(f"Invalid nested timing at CSV line {line_number}")

            for name, samples in (("av_end2end_delay", end_to_end), ("av_gpu_delay", gpu)):
                mean = statistics.fmean(samples)
                prior = float(source_summary[config][name])
                if not math.isclose(mean, prior, rel_tol=1e-10, abs_tol=1e-12):
                    raise ValueError(f"Aggregate mismatch for {name} at CSV line {line_number}")

            platform, bandwidth, resolution, airtime, power = config
            if (platform, bandwidth, resolution) != ("GeForce RTX 2080 Ti", 100, 100):
                continue
            if airtime not in target or power not in limits:
                continue

            if paired_ids is None:
                paired_ids = set(valid_ids)
            if paired_ids != set(valid_ids):
                raise ValueError(f"Selected image sets differ at CSV line {line_number}")
            residual = [total - component for total, component in zip(end_to_end, gpu)]
            selected[airtime, power] = dict(
                csv_line=line_number,
                gpu_platform=platform,
                bandwidth_rb=bandwidth,
                image_resolution_percent=resolution,
                airtime_ratio=airtime,
                gpu_power_limit_w=power,
                valid_images=len(valid_ids),
                listed_images=len(ids),
                e2e_mean_ms=f"{1000 * statistics.fmean(end_to_end):.3f}",
                gpu_mean_ms=f"{1000 * statistics.fmean(gpu):.3f}",
                e2e_minus_gpu_mean_ms=f"{1000 * statistics.fmean(residual):.3f}",
            )

    if checked != source_summary.keys():
        raise ValueError("Config sets differ between release CSVs")
    if set(selected) != {(airtime, power) for airtime in target for power in limits}:
        raise ValueError("Selected configuration missing")
    first = next(iter(selected.values()))
    with output_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=first.keys())
        writer.writeheader()
        writer.writerows(selected[key] for key in sorted(selected))
    print(f"PASS: {len(checked)} paired aggregate configurations, {len(selected)} displayed")
    print(f"Missing paired timings in release: {missing_pairs} of {len(checked) * 150}")
    print(f"Shared distinct image IDs in displayed configurations: {len(paired_ids)}")


if __name__ == "__main__":
    main()

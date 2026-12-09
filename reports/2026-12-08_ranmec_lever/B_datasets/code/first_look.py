"""Summarize the released NSDI '25 cloud-gaming request sample.

Doan Van Tai. Implemented with Codex assistance on 08/12/2026 for brief B.
"""

import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path


DEADLINE_MS = 100.0
SOURCE = "https://www.usenix.org/system/files/nsdi25-li-yang.pdf"
LATENCY_COLUMNS = ("interactive latency", "network latency", "non-network latency")


def quantile(sorted_values, percentile):
    """Linear interpolation at index (n - 1) * percentile / 100."""
    index = (len(sorted_values) - 1) * percentile / 100
    left = math.floor(index)
    right = math.ceil(index)
    return sorted_values[left] + (index - left) * (sorted_values[right] - sorted_values[left])


def summarize(group, rows):
    platform_type, access, platform_name = group
    summary = {
        "platform_type": platform_type,
        "access": access,
        "platform_name": platform_name,
        "n": len(rows),
    }
    for idx, name in enumerate(("interactive", "network", "non_network")):
        durations = sorted(row[idx] for row in rows)
        for p in (50, 95, 99):
            summary[f"{name}_p{p}_ms"] = quantile(durations, p)
    late = sum(row[0] > DEADLINE_MS for row in rows)
    equal = sum(row[0] == DEADLINE_MS for row in rows)
    residual_late = sum(row[2] > DEADLINE_MS for row in rows)
    summary.update(
        observed_above_deadline=late,
        observed_at_deadline=equal,
        observed_above_deadline_pct=100 * late / len(rows),
        residual_above_deadline=residual_late,
        residual_above_deadline_pct=100 * residual_late / len(rows),
        late_with_residual_at_or_below_deadline=late - residual_late,
    )
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_csv", type=Path)
    parser.add_argument("out_dir", type=Path)
    args = parser.parse_args()

    groups = defaultdict(list)
    seen_rows = Counter()
    largest_closure_error_ms = 0.0
    with args.source_csv.open(newline="", encoding="utf-8-sig") as infile:
        for line, record in enumerate(csv.DictReader(infile), start=2):
            interactive, network, residual = row = tuple(
                float(record[column]) for column in LATENCY_COLUMNS
            )
            if not all(math.isfinite(value) and value >= 0 for value in row):
                raise ValueError(f"Invalid duration at CSV line {line}: {row}")
            closure_error_ms = abs(interactive - (network + residual))
            if closure_error_ms > 1e-9 or residual > interactive:
                raise ValueError(f"Non-closing latency components at CSV line {line}: {row}")
            largest_closure_error_ms = max(largest_closure_error_ms, closure_error_ms)
            platform_type = record["platform type"]
            access = record["network type"]
            platform_name = record["platform name"]
            for group in (
                ("all", "all", "all"),
                ("all", access, "all"),
                (platform_type, "all", "all"),
                (platform_type, access, "all"),
                (platform_type, "all", platform_name),
            ):
                groups[group].append(row)
            seen_rows[tuple(record.values())] += 1

    if not groups:
        raise ValueError("Input CSV contains no data rows")
    summaries = [summarize(group, groups[group]) for group in sorted(groups)]
    metadata = {
        "source_csv": str(args.source_csv),
        "source_sha256": hashlib.sha256(args.source_csv.read_bytes()).hexdigest(),
        "deadline_ms": DEADLINE_MS,
        "deadline_source": SOURCE,
        "deadline_locator": "Section 1 (Motivation), Section 2.2 (General Statistics)",
        "exceedance_rule": "interactive latency > deadline_ms",
        "unit": "ms",
        "quantile_definition": "linear interpolation at index (n - 1) * p / 100",
        "source_rows": sum(seen_rows.values()),
        "duplicate_full_rows": sum(count - 1 for count in seen_rows.values()),
        "max_closure_error_ms": largest_closure_error_ms,
        "inclusion": "All rows of the public sample. No synthetic rows, seed, or simulation.",
        "residual_scope": "Same-row non-network latency as released, includes client and server",
    }
    args.out_dir.mkdir(parents=True, exist_ok=True)
    with (args.out_dir / "latency_summary.csv").open("w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
    (args.out_dir / "analysis_metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(metadata, ensure_ascii=False, indent=2))
    for summary in summaries:
        print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()

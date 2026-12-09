"""Extract independent public EDAF and RANalyzer uplink measurements."""
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median

import pyarrow.parquet as pq

BASE = Path("/home/vantai/papers/r2/ranmec/datasets/r2_channel")
LOG_PATTERN = re.compile(
    r"^(\S+) .*?\bPUSCH: rnti=(0x[\da-f]+) .*?crc=(\w+) .*?"
    r"\bsinr=([-+]?\d+(?:\.\d+)?)dB", re.I
)


def edaf_measurements():
    parquet = pq.ParquetFile(BASE / "edaf.parquet")
    rx = set()
    tx = defaultdict(set)
    for i in range(8):
        for direction, prefix, fields in (
            ("rx", f"rlc.reassembled.{i}.mac.demuxed",
             ("frame", "slot", "mcs", "timestamp", "hqround")),
            ("tx", f"rlc.queue.segments.{i}.phy.tx",
             ("frame", "slot", "mod_or", "timestamp", "rnti")),
        ):
            cols = [f"{prefix}.{field}" for field in fields]
            if cols[0] not in parquet.schema.names:
                continue
            rows = parquet.read(columns=cols).to_pydict()
            for frame, slot, value, ts, extra in zip(*(rows[col] for col in cols)):
                if None in (frame, slot, value, ts, extra):
                    continue
                if direction == "tx":
                    tx[frame, slot].add((ts, value, extra))
                elif extra == 0 and 0 <= value <= 28:
                    rx.add((frame, slot, ts, int(value)))
    match_counts = Counter()
    rntis = Counter()
    for frame, slot, ts, mcs in rx:
        matches = [(when, qm, rnti) for when, qm, rnti in tx[frame, slot]
                   if abs(when - ts) < 0.005]
        if len(matches) == 1:
            _, qm, rnti = matches[0]
            match_counts[f"{mcs}/{qm}"] += 1
            rntis[str(rnti)] += 1
    if len(rntis) != 1:
        raise ValueError(f"Expected a single UE in the pinned EDAF sample: {rntis}")
    data = {(round(ts * 1e6), mcs) for _, _, ts, mcs in rx}
    schema_audit = {"parquet_rows": parquet.metadata.num_rows, "rnti_joined": dict(rntis),
                    "mcs_qm_pairs": dict(sorted(match_counts.items()))}
    traces = {"edaf:sample_ue": [(ts / 1000, mcs) for ts, mcs in sorted(data)]}
    return traces, schema_audit


def ranalyzer_measurements():
    traces = defaultdict(list)
    for path in sorted(BASE.glob("ranalyzer*.log")):
        with path.open(errors="replace") as stream:
            for line in stream:
                match = LOG_PATTERN.search(line)
                if match:
                    stamp, rnti, crc, sinr = match.groups()
                    ts = datetime.fromisoformat(stamp)
                    # All stamps in one file use the same clock. Offset cancels.
                    t_ms = (ts - datetime(1970, 1, 1)).total_seconds() * 1000
                    traces[f"{path.stem}:{rnti}"].append((t_ms, float(sinr), crc))
    return traces


def gaps(rows):
    groups = []
    for row in sorted(rows):
        if not groups or row[0] - groups[-1][-1][0] > 100:
            groups.append([])
        groups[-1].append(row)
    return groups


def main():
    edaf, schema = edaf_measurements()
    metadata = {}
    for name, traces, col in (
        ("edaf", edaf, "mcs"), ("ranalyzer", ranalyzer_measurements(), "sinr_db")
    ):
        audit = {}
        with (BASE / f"{name}_ul.csv").open("w", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(["series", "time_ms", col])
            for series, samples in sorted(traces.items()):
                split = gaps(samples)
                for i, group in enumerate(split):
                    for row in group:
                        writer.writerow([f"{series}/{i}", round(row[0] - group[0][0], 3), row[1]])
                ordered = sorted(samples)
                delta = [b[0] - a[0] for a, b in zip(ordered, ordered[1:])]
                audit[series] = {
                    "samples": len(ordered), "median_gap_ms": median(delta) if delta else None,
                    "gaps_above_100_ms": sum(gap > 100 for gap in delta),
                    "max_continuous_ms": max(group[-1][0] - group[0][0] for group in split),
                    "min": min(row[1] for row in ordered), "max": max(row[1] for row in ordered),
                    "distribution": dict(Counter(row[1] for row in ordered)),
                }
                if col == "sinr_db":
                    audit[series]["crc"] = dict(Counter(row[2] for row in ordered))
        metadata[name] = audit
    Path("channel_audit.json").write_text(json.dumps({**metadata, "edaf_schema": schema}, indent=2) + "\n")
    for name, series in metadata.items():
        print(name, "series", len(series), "samples", sum(row["samples"] for row in series.values()),
              "max continuous ms", round(max(row["max_continuous_ms"] for row in series.values()), 2),
              "min", min(row["min"] for row in series.values()),
              "max", max(row["max"] for row in series.values()))


if __name__ == "__main__":
    main()

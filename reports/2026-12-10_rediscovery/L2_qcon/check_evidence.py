"""Recalculate published QCON ratios and inventory its public trace files."""

import csv
from decimal import Decimal
from pathlib import Path
import re

lane = Path(__file__).resolve().parent
papers = Path.home() / "papers/r2"
artifact = papers / "rediscovery/qcon"
sha = "4421da47c5a114747e3e15aca273d58bc9d216a5"
snapshot = artifact / f"artifact-{sha}" / f"qcon-nsdi26-{sha}"
pages = (papers / "sysrules/_src/P2_QCON_NSDI26.txt").read_text().split("\f")

comparisons = [
    ("Campus OpX", "bitrate Mbps", "5QI", "9.5", "QCON", "20.3", 11, "Bảng 2"),
    ("Campus OpX", "P01 FPS", "5QI", "8", "QCON", "38", 11, "Bảng 2"),
    ("GeForce Now", "bitrate Mbps", "5QI", "10.8", "QCON", "19.8", 12, "Bảng 3"),
    ("Xbox", "bitrate Mbps", "5QI", "10.4", "QCON", "17.9", 12, "Bảng 3"),
    ("Boosteroid", "bitrate Mbps", "5QI", "12.6", "QCON", "22.8", 12, "Bảng 3"),
    ("Fast ACK", "ACK latency ms", "Default 5G", "62", "QCON", "6", 13, "Hình 20"),
]

for page, row in [
    (11, r"5QI\s+74\.3±14\.4\s+9\.5±6\.3Mbps\s+38/8"),
    (11, r"QCON\s+91\.5±7\.7\s+20\.3±4\.5Mbps\s+53/38"),
    (12, r"5QI\s+10\.8±5\.7.*10\.4±3\.9.*12\.6±5\.5"),
    (12, r"QCON\s+19\.8±4\.2.*17\.9±3\.3.*22\.8±4\.7"),
    (13, r"averages 62 ms delay"),
    (13, r"QCON achieves 6 ms of average delay"),
]:
    assert re.search(row, pages[page - 1]), (page, row)

with (lane / "NUMBERS.csv").open("w", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow([
        "dieu_kien", "metric", "baseline", "so_baseline_tac_gia",
        "phuong_an", "so_phuong_an_tac_gia", "ty_so_tinh_lai",
        "chenh_lech_tinh_lai", "phan_tram_thay_doi_tinh_lai", "locator",
    ])
    for setting, metric, baseline, before, method, after, page, label in comparisons:
        base = Decimal(before)
        result = Decimal(after)
        ratio = result / base
        writer.writerow([
            setting, metric, baseline, before, method, after, f"{ratio:.4f}",
            f"{result - base:f}", f"{(ratio - 1) * 100:.2f}",
            f"QCON PDF tr. {page}, {label}",
        ])
        print(f"{setting} | {metric} | {before} → {after} | {ratio:.4f}×")

for relative_path, expected_count, expected_header in [
    ("emulator/network_emulation/available_bandwidth.csv", 77,
     ["timestamp_ms", "bandwidth_kbps", "latency_ms"]),
    ("emulator/network_emulation/sample_trace.csv", 11,
     ["timestamp_ms", "bandwidth_kbps", "latency_ms"]),
    ("testbed/oai/openairinterface5g/exec_scripts/channel_trace/traces.csv", 10_000,
     ["Value"]),
    ("testbed/oai/openairinterface5g/exec_scripts/channel_trace/values.csv", 10,
     ["Value", "Value+1", "Value+0", "Value-1"]),
]:
    with (snapshot / relative_path).open(newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        rows = list(reader)
    assert header == expected_header
    assert len(rows) == expected_count
    assert all(len(row) == len(header) for row in rows)
    print(f"{relative_path} | {len(rows)} dòng dữ liệu | {', '.join(header)}")

for name in ("additional_used.csv", "driving_traces.csv"):
    matches = list(snapshot.rglob(name))
    assert not matches, matches
    print(f"{name} | {len(matches)} file theo tên")

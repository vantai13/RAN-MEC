"""Descriptive fixed-rate screening of the four aligned Domino 15 MHz sessions.

Codex, 2026-12-10. Uses the original G0-P rate/capacity proxies. An observed
capacity bucket cannot determine how the network would respond to fixed traffic.
"""

import argparse
import csv
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import median


FORMATS = {"0_1": "up", "1_1": "down"}
FIXED_BPS = {"up": 5_700_000, "down": 2_900_000}
PRBS_PER_SECOND = 79 * 1_000


def capacity_bins(folder):
    ue_rntis = set(map(int, re.findall(r"\b\d+\b", (folder / "rnti.txt").read_text())))
    own_efficiency = defaultdict(list)
    other_prbs = defaultdict(int)

    with (folder / "dcilog.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        header = next(rows)
        columns = [header.index(name) for name in (
            "timestamp", "rnti", "dci_format", "frequency_length", "transport_block_size"
        )]
        for row in rows:
            timestamp, rnti, dci_format, width, tbs = (row[index] for index in columns)
            if dci_format not in FORMATS:
                continue
            key = (FORMATS[dci_format], math.floor(float(timestamp)))
            width = int(width)
            if int(rnti) in ue_rntis:
                if int(tbs) > 0 and width > 0:
                    own_efficiency[key].append(int(tbs) / width)
            else:
                other_prbs[key] += width
    return {key: median(values) for key, values in own_efficiency.items()}, other_prbs


def target_bins(path, offset_ms):
    with path.open(newline="") as stream:
        rows = csv.reader(stream)
        header = next(rows)
        target_column = header.index("pushback_target_rate_bps")
        observations = [
            (float(row[0]) + offset_ms, float(row[target_column]))
            for row in rows
            if row[1] == "network_controller" and row[target_column]
        ]
    start = math.ceil((min(timestamp for timestamp, _ in observations) + 30_000) / 1000)
    stop = math.floor(max(timestamp for timestamp, _ in observations) / 1000)
    by_second = defaultdict(list)
    for timestamp, target in observations:
        by_second[math.floor(timestamp / 1000)].append(target)
    return range(start, stop), {second: median(values) for second, values in by_second.items()}


def screen(session, folder, efficiency, other_prbs, haircut):
    side = session["direction"]
    candidate = FIXED_BPS[side]
    path, = folder.glob(f'*-gcc-{session["peer"]}.csv')
    seconds, target = target_bins(path, float(session["align_off_ms"]))
    cap_hits = cap_missing = target_hits = target_missing = 0
    for second in seconds:
        # Reuse the G0-P proxy with a completed one-second bin and up to a
        # five-second carry-forward. The bin is descriptive, not a predictor.
        bpp = next((efficiency[(side, prior)] for prior in range(second, second - 6, -1)
                    if (side, prior) in efficiency), None)
        if bpp is None:
            cap_missing += 1
        else:
            available = max(0, PRBS_PER_SECOND - other_prbs[(side, second)])
            cap_hits += haircut * bpp * available >= candidate
        if second not in target:
            target_missing += 1
        else:
            target_hits += target[second] >= candidate
    return {
        "session": session["exp"],
        "direction": side,
        "capacity_multiplier": haircut,
        "fixed_target_mbps": candidate / 1e6,
        "full_bins": len(seconds),
        "capacity_proxy_ge_fixed_bins": cap_hits,
        "capacity_proxy_missing_bins": cap_missing,
        "gcc_target_ge_fixed_bins": target_hits,
        "gcc_target_missing_bins": target_missing,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("domino_root", type=Path)
    parser.add_argument("sessions_csv", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()

    sessions = defaultdict(list)
    with args.sessions_csv.open(newline="") as stream:
        for row in csv.DictReader(stream):
            if row["cell"] == "T-Mobile_15MHz" and float(row["align_corr"] or 0) >= 0.5:
                sessions[row["exp"]].append(row)
    assert len(sessions) == 4
    results = []
    for exp, peers in sorted(sessions.items()):
        folder = args.domino_root / "T-Mobile_15MHz" / f"data_exp{int(exp):04d}"
        efficiency, other_prbs = capacity_bins(folder)
        for session in peers:
            for haircut in (1.0, 0.5):
                results.append(screen(session, folder, efficiency, other_prbs, haircut))
    assert len(results) == 16
    with args.output_csv.open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    main()

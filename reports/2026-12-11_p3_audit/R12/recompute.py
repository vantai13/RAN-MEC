import argparse
import ast
import csv
import math
import re
from pathlib import Path
from statistics import mean


def read_edge(path):
    csv.field_size_limit(2_000_000)
    selected = {}
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            airtime = float(row["airtime_ratio"])
            if (row["gpu_platform"].strip(), int(row["BW"]), int(row["img_resolution"]),
                int(row["gpu_power"])) != ("GeForce RTX 2080 Ti", 100, 100, 280):
                continue
            if airtime not in {0.2, 1.0}:
                continue
            if airtime in selected:
                raise ValueError(f"Duplicate configuration in {path}: {airtime}")
            selected[airtime] = row
        if set(selected) != {0.2, 1.0}:
            raise ValueError(f"Missing configuration in {path}")
    return selected


def recompute_edge(root, output):
    raw = read_edge(root / "EDGE-all.csv")
    summary = read_edge(root / "EDGE-summary.csv")
    fields = ("end2end_delay", "gpu_delay")
    id_sets = []
    records = []
    for airtime in (1.0, 0.2):
        row, reference = raw[airtime], summary[airtime]
        if row["date_exp"] != reference["date_exp"]:
            raise ValueError("Raw and summary experiment IDs differ")
        ids = ast.literal_eval(row["im_ids"])
        values = [ast.literal_eval(row[key]) for key in fields]
        if len(ids) != len(set(ids)) or any(len(x) != len(ids) for x in values):
            raise ValueError("Missing image timing or duplicate image ID")
        if any(not math.isfinite(x) or x < 0 for series in values for x in series):
            raise ValueError("Invalid timing in audited configuration")
        id_sets.append(set(ids))
        computed = [mean(x) * 1000 for x in values]
        reported = [float(reference["av_" + key]) * 1000 for key in fields]
        if any(not math.isclose(a, b, rel_tol=1e-12) for a, b in zip(computed, reported)):
            raise ValueError(f"Summary disagrees with vectors: {computed}, {reported}")
        records.append((row["date_exp"], airtime, row["gpu_power"], len(ids),
                        *[f"{value:.9f}" for value in (*computed, *reported)]))
    if id_sets[0] != id_sets[1]:
        raise ValueError("Experiment arms use different images")
    with output.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("date_exp", "airtime_ratio", "gpu_power_w", "matched_images",
                         "e2e_mean_ms", "gpu_mean_ms", "summary_e2e_ms", "summary_gpu_ms"))
        writer.writerows(records)
    print("EdgeBOL PASS: two experiment IDs match summaries and share the same image IDs")
    for record in records:
        print(record)


def recompute_fcc(root):
    for name, states in (("DIRS-SEP", ("FL", "GA", "NC", "SC", "TN", "VA")),
                         ("DIRS-OCT", ("GA", "NC", "SC", "TN"))):
        rows = re.findall(r"^\s*TOTAL\s+-\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)%",
                          (root / (name + ".txt")).read_text(), re.MULTILINE)
        if len(rows) != len(states):
            raise ValueError(f"Unexpected number of state totals in {name}, got {rows}")
        counts = [(int(served.replace(",", "")), int(out.replace(",", "")))
                  for served, out, _ in rows]
        for state, (served, out) in zip(states, counts):
            print(f"{name} {state}: {out}/{served} = {100*out/served:.6f}%")
        served, out = map(sum, zip(*counts))
        print(f"{name} all: {out}/{served} = {100*out/served:.6f}%")
    print("FCC PASS: totals read from six September and four October state tables")
    for carrier, complete, attempted in (("AT&T", 7, 13), ("Verizon", 5, 9),
                                          ("T-Mobile", 12, 12)):
        fails = attempted - complete
        print(f"Notre Dame QoE Fig. 9b {carrier}: {fails}/{attempted} = {100*fails/attempted:.6f}%")
    for exposure, failures in ((42300, 4275), (2640, 284), (1650, 464)):
        print(f"SCGFailure Table IV: {failures} / {exposure} exposure minutes "
              f"= {60*failures/exposure:.6f} reports per measured hour")


def recompute_scg(root):
    for carrier_sample in ("a-d1", "a-d2", "t-d1"):
        path = root / f"SCG-duration-{carrier_sample}.csv"
        with path.open(newline="") as stream:
            points = [(float(x), float(y)) for x, y in csv.reader(stream)]
        duration, cdf = zip(*points)
        n = len(points)
        if sorted(duration) != list(duration) or not all(
            math.isclose(y, rank / n, abs_tol=1e-8)
            for rank, y in enumerate(cdf, 1)
        ):
            raise ValueError(f"{path} does not have one CDF rank per row")
        longer = sum(x > 30 for x in duration)
        shorter = sum(x < 5 for x in duration)
        print(f"SCG Fig. 13(a) {carrier_sample}: >30 s {longer}/{n}; "
              f"<5 s {shorter}/{n}; maximum {max(duration):.6f} s")
    with (root / "SCG-demo.csv").open(newline="") as stream:
        times = [float(row["time"]) for row in csv.DictReader(stream)]
    gaps = [round(b - a, 3) for a, b in zip(times, times[1:])]
    print(f"SCG example time: {len(times)} rows; {gaps.count(0.1)}/{len(gaps)} "
          f"adjacent gaps of 0.1 s; maximum gap {max(gaps)} s")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("downloads", type=Path)
    parser.add_argument("edge_output", type=Path)
    args = parser.parse_args()
    recompute_edge(args.downloads, args.edge_output)
    recompute_fcc(args.downloads)
    recompute_scg(args.downloads)


if __name__ == "__main__":
    main()

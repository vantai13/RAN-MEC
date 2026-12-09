"""Compare the selected I1 control configuration in M9 production and the M10 pilot."""

import argparse
import csv
from pathlib import Path


KEYS = ("regime", "generator", "variant", "load", "competitors", "clock", "harq",
        "generator_parameters", "window_ms")
FIELDS = ("cell_id", "seed_count", "c_ctrl", "control_met", "cutover_met", "protected_offered")


def i1_rows(path):
    rows = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["level"] != "I1":
                continue
            key = tuple(row[name] for name in KEYS)
            if key in rows:
                raise ValueError(f"Duplicate I1 row in {path}: {key}")
            offered = row["c_ctrl_control_protected_offered"]
            if offered != row["c_ctrl_cutover_protected_offered"]:
                raise ValueError(f"Unmatched protected offered in {path}: {key}")
            rows[key] = (row["cell_id"], row["seed_count"], row["c_ctrl"],
                         row["c_ctrl_control_protected_met"], row["c_ctrl_cutover_protected_met"], offered)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m9", required=True, type=Path)
    parser.add_argument("--m10", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    before, after = map(i1_rows, (args.m9, args.m10))
    if not after:
        raise ValueError("No M10 I1 pilot rows")
    with args.out.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([*KEYS, *(f"{prefix}_{field}" for prefix in ("m9", "m10") for field in FIELDS)])
        for key, values in after.items():
            writer.writerow([*key, *before.get(key, (None,) * len(FIELDS)), *values])
    print(f"{len(after.keys() & before.keys())}/{len(after)} matched cell-window scenarios")


if __name__ == "__main__":
    main()

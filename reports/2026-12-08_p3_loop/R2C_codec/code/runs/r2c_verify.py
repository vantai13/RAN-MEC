"""Independent integer checks of raw pairing and the reported premise totals."""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import json


def audit(path, rows, after=None):
    joined = defaultdict(dict)
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            cell, window = row["cell"], int(row["window"])
            seed, arm = int(row["seed"]), row["arm"]
            assert seed in range(28000, 28010)
            panel = joined[cell, window, seed]
            assert arm not in panel
            panel[arm] = row
            rows[0] += 1
    for key, panel in joined.items():
        probe = panel.get("B0") if after is None else after[key]["B0"]
        assert (probe is not None and "OR" in panel)
        for arm, row in panel.items():
            for col in ("protected_n", "pre_n", "rival_n", "be_offered", "attainable", "oracle_upper",
                        "observation_ms", "slot_checks"):
                assert row[col] == probe[col], (key, arm, col)
            assert 0 <= int(row["usable"]) <= int(row["met"]) <= int(row["protected_n"])
            assert 0 <= int(row["pre_usable"]) <= int(row["pre_met"]) <= int(row["pre_n"])
            assert 0 <= int(row["rival_met"]) <= int(row["rival_n"])
            assert 0 <= int(row["be_delivered"]) <= int(row["be_offered"])
            assert int(row["rate_error_bytes"]) == 0
            if arm != "CTL":
                assert int(row["usable"]) <= int(panel["OR"]["usable"]) <= int(row["oracle_upper"])
                assert int(row["met"]) <= int(row["oracle_upper"])
            if arm.split("+")[0] == "B3":
                assert float(row["break_ms"]) == 114 and int(row["state_bytes"]) == 5_410_400
            if arm.split("+")[0] == "B0":
                assert float(row["break_ms"]) == 7 and int(row["state_bytes"]) == 2_300_000
            if arm == "CTL":
                assert float(row["break_ms"]) == 0 and int(row["state_bytes"]) == 0
        assert len([arm for arm in panel if arm == "CTL"]) == int(after is None)
    return joined


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("premise")
    p.add_argument("summary")
    p.add_argument("--methods")
    args = p.parse_args()
    rows = [0]
    raw = audit(args.premise, rows)
    raw_count = rows[0]
    extra = audit(args.methods, rows, raw) if args.methods else {}
    with open(args.summary, newline="") as f:
        summary = {(r["cell"], int(r["window"])): r for r in csv.DictReader(f)}
    weak = realistic = near = loss = attainable = 0
    by_cell = defaultdict(list)
    for (cell, window, seed), panel in raw.items():
        if extra.get((cell, window, seed)):
            panel = panel | extra[cell, window, seed]
        attainable += int(panel["B0"]["attainable"])
        by_cell[cell, window].append(panel)
    assert by_cell.keys() == summary.keys()
    for key, seeds in by_cell.items():
        assert len(seeds) == 10
        row = summary[key]
        viable = [s for s in seeds if s["B0"]["attainable"] == "1"]
        assert int(row["n_attainable"]) == len(viable)
        if not viable:
            continue
        count = len(viable)
        realistic += 1
        delta = loss_sum = gap = 0
        for seed in viable:
            c, b, incumbent = (seed[label] for label in ("CTL", "B0", row["incumbent"]))
            delta += (int(c["usable"]) - int(b["usable"])) - (int(c["met"]) - int(b["met"]))
            loss_sum += int(c["usable"]) - int(incumbent["usable"])
            gap += int(seed["OR"]["oracle_upper"]) - int(incumbent["usable"])
        assert abs(float(row["delta"]) - Fraction(delta, count)) <= 1e-10
        assert abs(float(row["baseline_loss"]) - Fraction(loss_sum, count)) <= 1e-10
        assert abs(float(row["upper_gap"]) - Fraction(gap, count)) <= 1e-10
        weak += 2 * delta < count
        loss += 2 * loss_sum >= count
        near += 2 * loss_sum >= count and 2 * gap <= count
    print(json.dumps(dict(cells=len(summary), realistic=realistic, weak_delta=weak, loss_cells=loss,
                          near_upper=near, pairs=len(raw), attainable_pairs=attainable,
                          raw_rows=raw_count, method_rows=rows[0] - raw_count,
                          oracle_violations=0, shared_control_multiplicity_violations=0,
                          reference_copy_violations=0), sort_keys=True))


if __name__ == "__main__":
    main()

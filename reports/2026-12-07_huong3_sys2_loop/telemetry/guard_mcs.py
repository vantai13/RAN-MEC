"""Evaluate causal DCI guards on exposed SYS2 traces. No native execution."""
import argparse
import csv
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SYS2 = ROOT.parents[1] / "2026-12-07_huong3_sys2"
sys.path.insert(0, str(SYS2 / "frontier"))
from events import read_native
from evaluate import assess

MS = 1_000_000
WINDOWS = (40, 20, 80)
MCS_FEATURES = ("minimum_mcs", "p10_mcs", "median_mcs", "mean_mcs")
TBS_FEATURES = ("tbs1080_share", "tbs1620_share")
CONTRACTS = (("sys1", (2, 3)), ("static33", (3, 3)))


def features(path):
    prefix = []
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            timestamp = int(row["t_ns"])
            if timestamp >= 320 * MS:
                break
            if row["kind"] == "dci_new" and row["site"] == "0":
                mcs, tbs = int(row["seq"]), int(row["bytes"])
                assert 0 <= mcs <= 28 and tbs > 0
                prefix.append((timestamp, mcs, tbs))
    parsed = {}
    for window in WINDOWS:
        observed = [(mcs, tbs) for time, mcs, tbs in prefix if time >= (320-window)*MS]
        n = len(observed)
        summary = {"n": n}
        if n >= 4:
            mcs = sorted(mcs for mcs, _ in observed)
            summary.update(minimum_mcs=mcs[0], p10_mcs=mcs[(n+9)//10-1],
                           median_mcs=Fraction(mcs[(n-1)//2]+mcs[n//2],2),
                           mean_mcs=Fraction(sum(mcs),n),
                           tbs1080_share=Fraction(sum(x >= 1080 for _,x in observed),n),
                           tbs1620_share=Fraction(sum(x >= 1620 for _,x in observed),n))
        parsed[window] = summary
    return parsed


def dataset(native, split):
    manifest = native / split / "manifest.json"
    rows = []
    for row in read_native(native, manifest, 460):
        assert row["topology"] == "reserved50" and row["bandwidth"] == 25 and row["scheduler"] == "rr"
        assert row["return_code"] == 0 and row["arrival_verified"]
        decisions = {name: assess(row, 12, pair) for name,pair in CONTRACTS}
        rows.append({"id": row["id"], "rate": row["rate"],
                     "features": features(native / row["path"]), "decisions": decisions})
    return rows


def candidate_rules():
    for max_rate, window, feature in product((None, 4), WINDOWS, MCS_FEATURES+TBS_FEATURES):
        thresholds = range(29) if feature in MCS_FEATURES else (Fraction(k,10) for k in range(11))
        for threshold in thresholds:
            yield {"max_rate": max_rate, "window_ms": window, "feature": feature,
                   "threshold": threshold}


def accepts(row, rule):
    value = row["features"][rule["window_ms"]].get(rule["feature"])
    return (value is not None and value >= rule["threshold"] and
            (rule["max_rate"] is None or row["rate"] <= rule["max_rate"]))


def selected(rows, candidate):
    if candidate is None:
        return []
    return [row for row in rows if accepts(row, candidate)]


def compare(rows, issued_rows, contract):
    all_decisions = [r["decisions"][contract] for r in rows]
    issued = [r["decisions"][contract] for r in issued_rows]
    assert all(d["compliant"] is not None for d in all_decisions)
    return {
        "episodes": len(rows),
        "compliant": sum(d["compliant"] for d in all_decisions),
        "issued": len(issued),
        "issued_compliant": sum(d["compliant"] for d in issued),
        "issued_noncompliant": sum(not d["compliant"] for d in issued),
        "invalid_issued": sum(not d["valid"] for d in issued),
        "correct_approvals": sum(d["approve"] and d["compliant"] for d in issued),
        "valid_correct_approvals": sum(d["approve"] and d["compliant"] and d["valid"] for d in issued),
        "false_approvals": sum(d["approve"] and not d["compliant"] for d in issued),
        "false_approvals_valid": sum(d["approve"] and not d["compliant"] and d["valid"] for d in issued),
        "theorem_violation": sum(d["theorem_violation"] for d in issued),
    }


def pick(rows, contract):
    best_by_feature = {}
    best = None
    attempts = 0
    hits = 0
    for rule in candidate_rules():
        kept = selected(rows, rule)
        invalid = sum(not r["decisions"][contract]["valid"] for r in kept)
        count = len(kept)
        attempts += 1
        if count < 24 or 20*invalid > count:
            continue
        hits += 1
        key = rule["feature"]
        if key not in best_by_feature or count > best_by_feature[key]["support"]:
            best_by_feature[key] = {"rule": rule, "support": count, "invalid": invalid}
        if best is None or count > best["support"]:
            best = {"rule": rule, "support": count, "invalid": invalid}
    return best, best_by_feature, {"attempts": attempts, "cal_eligible": hits}


def gate(grade):
    return (grade["issued"] >= 24 and grade["issued_compliant"] > 0 and
            grade["issued_noncompliant"] > 0 and 20*grade["invalid_issued"] <= grade["issued"] and
            4*grade["valid_correct_approvals"] >= grade["compliant"] and
            grade["theorem_violation"] == 0 and grade["false_approvals_valid"] == 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", type=Path, default=SYS2/"native")
    args = parser.parse_args()
    panels = {split: dataset(args.native, split) for split in ("cal", "heldout", "shift")}
    out = {"contracts": {}}
    for name, _ in CONTRACTS:
        best, best_by_feature, stats = pick(panels["cal"],name)
        report = {"chosen": best, "cal_feature_frontier": best_by_feature, **stats}
        rule = None if best is None else best["rule"]
        for split, rows in panels.items():
            kept = selected(rows,rule)
            report[split] = {"guarded": compare(rows, kept, name),
                             "sys1_same_scope": compare(rows,kept,"sys1"),
                             "unconditional": compare(rows,rows,name)}
        report["nominal_gate"] = gate(report["heldout"]["guarded"])
        out["contracts"][name] = report
    print(json.dumps(out,indent=2,default=str))


if __name__ == "__main__":
    main()

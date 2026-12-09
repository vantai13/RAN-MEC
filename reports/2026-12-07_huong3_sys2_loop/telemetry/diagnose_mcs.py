"""Mechanism diagnostic after the MCS exploration gated out."""
from collections import Counter
from fractions import Fraction
import json

from guard_mcs import CONTRACTS, SYS2, WINDOWS, candidate_rules, compare, dataset, selected


def diagnose(rows, contract):
    attempts = []
    for rule in candidate_rules():
        kept = selected(rows, rule)
        if len(kept) >= 24:
            invalid = sum(not r["decisions"][contract]["valid"] for r in kept)
            attempts.append((Fraction(invalid,len(kept)),rule,kept))
    best = min(attempts,key=lambda item: (item[0],-len(item[2])))
    plausible = len([item for item in attempts if item[0] <= Fraction(2,25)])
    return {"minimum_cal_invalid_candidate": best[1],
            "counts": compare(rows,best[2],contract),
            "guards_with_minimum_support": len(attempts),
            "guards_with_support_and_invalid_le_8pct": plausible}


def distribution(rows, window):
    cells = {"valid":Counter(), "invalid":Counter()}
    for row in rows:
        state = "valid" if row["decisions"]["static33"]["valid"] else "invalid"
        mcs = row["features"][window].get("minimum_mcs")
        cells[state][str(mcs)] += 1
    return cells


if __name__ == "__main__":
    cal = dataset(SYS2 / "native", "cal")
    print(json.dumps({"closest_cal": {name:diagnose(cal,name) for name, _ in CONTRACTS},
                      "minimum_mcs_cal_hist": {w:distribution(cal,w) for w in WINDOWS}},
                     indent=2, default=str))

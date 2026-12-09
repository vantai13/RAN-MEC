"""Compare the M3 Fig. 9 pilot ledger to the existing H_SPLIT v5b ledger."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("premise", type=Path)
    parser.add_argument("h_split", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = []
    with args.premise.open() as actual, args.h_split.open() as expected:
        m3 = {
            (r["group"], r["window_ms"], r["branch"], r["policy"]): r
            for r in csv.DictReader(actual)
            if r["scope"] == "cell" and r["split"] == "pilot" and r["p"] == "Fig9"
            and r["policy"] in ("T", "B", "O")
        }
        official = [r for r in csv.DictReader(expected) if r["scope"] == "cell"
                    and r["split"] == "pilot" and r["menu"] == "published"]
    fields = ("handovers", "offered", "met")
    columns = dict(zip(("T", "B", "O"), ("t_met", "b_met", "o_extended_met"), strict=True))
    for source in official:
        for policy, column in columns.items():
            key = (source["group"], source["window_ms"], source["branch"], policy)
            own = m3.pop(key)
            expected = [source[f] for f in fields[:2]] + [source[column]]
            expected += [source["extended_upper_met"]] if policy == "O" else []
            checked = (*fields, "oracle_upper_bound") if policy == "O" else fields
            for field, value in zip(checked, expected, strict=True):
                assert abs(Decimal(own[field]) - Decimal(value)) <= Decimal("0.000000001"), (key, field)
                result.append(dict(cell=key[0], window_ms=key[1], branch=key[2], policy=key[3],
                                   field=field, m3=own[field], ladder_h_split=value))
    assert not m3 and len(official) == 42 and len(result) == 420
    with args.output.open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(result[0]))
        writer.writeheader()
        writer.writerows(result)
    print(f"PASS {len(official)} cell/branch/window rows and {len(result)} field comparisons")


if __name__ == "__main__":
    main()

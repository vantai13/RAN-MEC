"""Grade UE-side telemetry as an observability ceiling, on the old cal split only."""
import argparse
import csv
from fractions import Fraction
from itertools import product
import json
from math import log10
from pathlib import Path
from statistics import mean, median
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
from capture import NATIVE, sha256
from guard_mcs import CONTRACTS, WINDOWS, compare, dataset, gate

MEASURES = {"rsrp_w":(-130,-40), "sinr_linear":(-10,55)}
STATS = ("min","p10","median","mean")


def read_features(path):
    with path.open(newline="") as stream:
        records = list(csv.DictReader(stream))
    assert len(records) >= 4
    assert all(230_000_000 <= int(r["t_ns"]) <= 310_000_000 for r in records)
    fields = {}
    for measure, window in product(MEASURES, WINDOWS):
        values = sorted(10*log10(float(row[measure]))+(30 if measure=="rsrp_w" else 0)
                        for row in records if int(row["t_ns"]) >= (310-window)*1_000_000)
        if len(values) >= 4:
            fields[measure,window] = dict(zip(STATS,(values[0],values[(len(values)+9)//10-1],
                                                    median(values),mean(values)),strict=True))
    return fields


def features(record, measure, window, stat):
    return record["ue"].get((measure,window),{}).get(stat)


def metric_auc(rows, measure, window, stat, contract):
    eligible = [(features(row,measure,window,stat),row["decisions"][contract]["valid"]) for row in rows]
    a = [score for score,valid in eligible if valid and score is not None]
    b = [score for score,valid in eligible if not valid and score is not None]
    wins = sum(x > y for x in a for y in b)
    ties = sum(x == y for x in a for y in b)
    pairs = len(a)*len(b)
    return {"auc":float(Fraction(2*wins+ties,2*pairs)) if pairs else None,
            "ties":ties,"pairs":pairs,"invalid":len(b),"valid":len(a)}


def candidates(rows,contract):
    options = []
    lowest = None
    tested = 0
    for max_rate, measure, window, stat in product((None,4),MEASURES,WINDOWS,STATS):
        lo,hi = MEASURES[measure]
        fe = [(features(row,measure,window,stat), row) for row in rows
              if max_rate is None or row["rate"] <= max_rate]
        for th in range(lo,hi+1):
            tested += 1
            kept = [row for value,row in fe if value is not None and value >= th]
            if len(kept) < 24:
                continue
            invalid = sum(not row["decisions"][contract]["valid"] for row in kept)
            key = (Fraction(invalid,len(kept)), -len(kept))
            rule = {"max_rate":max_rate,"measure":measure,"window_ms":window,"stat":stat,"minimum_db":th}
            if lowest is None or key < lowest[0]:
                lowest = key,rule,kept
            if invalid * 20 <= len(kept):
                options.append((len(kept),rule,kept))
    winner = max(options,key=lambda item:item[0]) if options else None
    if winner is None:
        chosen_grade = compare(rows,[],contract)
        chosen = None
    else:
        _,chosen,subset = winner
        chosen_grade = compare(rows,subset,contract)
    baseline = compare(rows,subset,"sys1") if winner else compare(rows,[],"sys1")
    return {"rules":tested,"matched_validity":len(options),"rule":chosen,
            "grade":chosen_grade,"sys1_same_scope":baseline,
            "old_cal_exploratory_gate":gate(chosen_grade),
            "lowest_invalid": {"rule":lowest[1],"grade":compare(rows,lowest[2],contract)} if lowest else None}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--capture",type=Path,default=ROOT/"raw")
    args = cli.parse_args()
    capture = json.loads((args.capture/"manifest.json").read_text())
    source = {row["id"]:row for row in dataset(NATIVE,"cal")}
    assert len(capture) == len(source) == 240
    assert len({rec["id"] for rec in capture}) == 240
    rows = []
    for rec in capture:
        sidecar = args.capture/rec["telemetry"]
        assert rec["stdout_verified"] and rec["stdout_sha256"] == rec["original_stdout_sha256"]
        assert sha256(sidecar)==rec["telemetry_sha256"]
        row = source[rec["id"]]
        rows.append({**row,"ue":read_features(sidecar)})
    output = {}
    for contract,_ in CONTRACTS:
        auc = {f"{m}/{w}/{s}":metric_auc(rows,m,w,s,contract)
               for m,w,s in product(MEASURES,WINDOWS,STATS)}
        result = candidates(rows,contract)
        output[contract] = {**result,"auc":auc}
    print(json.dumps(output,indent=2))


if __name__ == "__main__":
    main()

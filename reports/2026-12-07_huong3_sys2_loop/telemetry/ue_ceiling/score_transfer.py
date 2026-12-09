"""Score the frozen minimum RSRP threshold, without fitting or reading distance."""
import argparse
import json
from pathlib import Path
from math import comb

from capture import sha256
from score_ue import ROOT, dataset, compare, gate, read_features, metric_auc

THRESHOLD = -88


def binom_cdf(k,n,p):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))


def cdf_root(k,n,alpha):
    lo,hi = 0.0,1.0
    for _ in range(70):
        p = (lo+hi)/2
        if binom_cdf(k,n,p) > alpha:
            lo = p
        else:
            hi = p
    return (lo+hi)/2


def interval(x,n):
    if not n:
        return None
    return [0 if not x else cdf_root(x-1,n,0.975),1 if x==n else cdf_root(x,n,0.025)]


def metrics(grade):
    for count,denom,key in (("valid_correct_approvals","compliant","coverage_valid"),
                            ("invalid_issued","issued","invalid_issued"),
                            ("false_approvals","issued_noncompliant","false_given_issued_noncompliant")):
        grade[key+"_ci95"] = interval(grade[count],grade[denom])
    approvals = grade["correct_approvals"]+grade["false_approvals"]
    grade["false_given_approval_ci95"] = interval(grade["false_approvals"],approvals)
    return grade


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--native",type=Path,required=True)
    cli.add_argument("--panel",choices=("heldout","truth2","shift2"),required=True)
    cli.add_argument("--capture",type=Path,required=True)
    args = cli.parse_args()
    receipt = json.loads((args.capture/"manifest.json").read_text())
    rows = {row["id"]:row for row in dataset(args.native,args.panel)}
    assert len(rows) == len(receipt) == (120 if args.panel == "shift2" else 240)
    assert len({rec["id"] for rec in receipt}) == len(receipt)
    approved_scope = []
    for rec in receipt:
        sidecar = args.capture/rec["telemetry"]
        assert rec["stdout_verified"] and rec["stdout_sha256"]==rec["original_stdout_sha256"]
        assert rec["last_ns"] <= 310_000_000 and rec["samples_at_or_after_290ms"] >= 4
        assert sha256(sidecar)==rec["telemetry_sha256"]
        row = rows[rec["id"]]
        row["ue"] = read_features(sidecar)
        value = row["ue"].get(("rsrp_w",20),{}).get("min")
        if value is not None and value >= THRESHOLD:
            approved_scope.append(row)
    observed = list(rows.values())
    new = compare(observed,approved_scope,"static33")
    verdict = gate(new)
    result = {"panel":args.panel,"rule_min_rsrp_dbm":THRESHOLD,"bytes_match":len(receipt),
              "telemetry_cadence_ns":1_000_000,"lag_model_ms":10,
              "heldout_gate":verdict,"issued_ids":[row["id"] for row in approved_scope],
              "guarded_static33":metrics(new),
              "sys1_same_scope":metrics(compare(observed,approved_scope,"sys1")),
              "unguarded_static33":metrics(compare(observed,observed,"static33")),
              "unguarded_sys1":metrics(compare(observed,observed,"sys1")),
              "rsrp_for_validity_auc":metric_auc(observed,"rsrp_w",20,"min","static33")}
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()

"""Lock, calibrate one joint episode score, and evaluate the SYS2 frontier."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from functools import cache
import itertools
import json
import math
from pathlib import Path

from events import CFG, H, NS, OPPORTUNITIES, ROOT, digest, read_native
from risk import binomial_interval, conformal

LADDER = tuple(map(tuple, CFG["conformal_ladder"]))
PRIMARY = CFG["primary_deadline_ms"]
EPSILON = Fraction(CFG["epsilon_numerator"], CFG["epsilon_denominator"])
ALPHA = Fraction(CFG["alpha_numerator"], CFG["alpha_denominator"])
FLOORS, TAILS = CFG["static_floors"], CFG["static_tails_ms"]


@cache
def interval(n, total):
    return binomial_interval(n, total)


def floor_counts(row, k):
    q, got = row["stage1_ready"], row["stage1_submitted"]
    return dict(short=sum(n < min(b, k) for b,n in zip(q,got,strict=True)),
                empty=sum(b == 0 for b in q),
                full_support=sum(k > 0 and b >= k for b in q),
                demand_limited=sum(0 < b < k for b in q))


def tail_counts(row, length):
    outcomes = Counter()
    capture = row["capture_ns"]
    for t, ready in row["tail_pairs"]:
        due = t + length * NS
        if ready is not None:
            outcomes["late" if ready > due else "on_time"] += 1
        elif capture >= due:
            outcomes["missing_after_due"] += 1
        else:
            outcomes["censored"] += 1
    return dict(outcomes)


def validity(row, k, length, actual_schedule=False):
    floor = floor_counts(row, k)
    if actual_schedule:
        floor["short"] = 0
    tail = tail_counts(row, length)
    state_valid = not row["issues"]
    arrival_valid = row["arrival_verified"]
    return dict(valid=state_valid and arrival_valid and not floor["short"] and
                      set(tail) <= {"on_time"}, arrival_valid=arrival_valid,
                model_valid=state_valid, floor=floor, tail=tail)


def score(row):
    for i,(k,l) in enumerate(LADDER):
        if validity(row,k,l)["valid"]:
            return i
    return float("inf")


def conditional_distance(row):
    distance = row.get("distance", row.get("distance_m", row.get("protected_distance_m")))
    if distance is None:
        raise ValueError("Native manifest must report distance known before cutover")
    return distance <= CFG["conditional_max_distance_m"]


def eligibility_guard(row):
    scheduler = row.get("scheduler")
    prb = row.get("protected_prb", row.get("bandwidth"))
    if prb is None or scheduler is None:
        raise ValueError(f"Incomplete pre-decision reservation metadata for {row.get('id')}: scheduler={scheduler} prb={prb}")
    return (scheduler.lower() == CFG["required_in_scope"]["scheduler"] and
            prb == CFG["required_in_scope"]["protected_prb"] and not row["topology_shared"])


def fifo_bound(plan, capacity, q, submit_deadline):
    """Exact one-stage bound with exact per-bucket arrivals and full service to the horizon."""
    if submit_deadline < 1 or len(capacity) < len(plan) + submit_deadline - 1:
        return None
    prefix = [0, *itertools.accumulate(capacity)]
    late = 0
    for t,n in enumerate(plan):
        due = prefix[t+submit_deadline] - prefix[t]
        late += min(n,max(0,q+n-due))
        q = max(0,q+n-capacity[t])
    return late


def outcome(row, deadline):
    observed = Counter()
    for ingress, _submit, done in row["outcome_pairs"]:
        due = ingress + deadline * NS
        if done is not None:
            observed["late" if done > due else "on_time"] += 1
        elif row["capture_ns"] >= due:
            observed["late"] += 1
        else:
            observed["unknown"] += 1
    n = observed.total()
    return (None if not n or observed["unknown"] else Fraction(observed["late"], n) <= EPSILON,
            observed["late"], n)


def tx_cutoff_misses(row, submit_deadline):
    return sum(last is None or last > (ing // NS + submit_deadline) * NS
               for ing,last,_ in row["outcome_pairs"])


def assess(row, deadline, pair, diagnostic=False):
    safe, miss, n = outcome(row, deadline)
    observed = dict(compliant=safe, packet_misses=miss, eligible=n)
    if pair is None:
        return {**observed, "issued": False, "approve": False, "valid": None}
    k,l = pair
    cap = row["stage1_submitted"] if diagnostic else [k] * len(OPPORTUNITIES)
    total = sum(row["plan"])
    bound = fifo_bound(row["plan"],cap,row["q_tx"],deadline-l)
    approved = bound is not None and total > 0 and Fraction(bound,total) <= EPSILON
    observed_validity = validity(row,k,l,actual_schedule=diagnostic)
    cutoff = tx_cutoff_misses(row, deadline-l) if bound is not None else None
    theorem_violation = bool(observed_validity["valid"] and safe is not None and bound is not None and
                             (not miss <= cutoff <= bound))
    return {**observed, "issued": True, "k": k, "tail_ms": l, "bound": bound, "cutoff": cutoff,
            "approve": approved, **observed_validity, "theorem_violation": theorem_violation}


def replay_pair(row):
    if not row["arrival_verified"] or row["issues"]:
        return None
    if any(ready is None for _,ready in row["tail_pairs"]):
        return None
    l = max((math.ceil((ready-t)/NS) for t,ready in row["tail_pairs"]), default=0)
    return 0,l


def aggregate(rows, inference=True):
    n = len(rows)
    issued = [r for r in rows if r["issued"]]
    approved = [r for r in rows if r["approve"]]
    counts = dict(episodes=n,
                  issued=len(issued),
                  compliant=sum(r["compliant"] is True for r in rows),
                  noncompliant=sum(r["compliant"] is False for r in rows),
                  censored_label=sum(r["compliant"] is None for r in rows),
                  valid=sum(r["valid"] is True for r in issued),
                  invalid_issued=sum(r["valid"] is False for r in issued),
                  model_violation=sum(not r["model_valid"] for r in issued),
                  arrival_violation=sum(not r["arrival_valid"] for r in issued),
                  floor_violation=sum(r["floor"]["short"] > 0 for r in issued),
                  tail_violation=sum(set(r["tail"]) - {"on_time"} != set() for r in issued),
                  tail_missing_after_due=sum(r["tail"].get("missing_after_due",0) for r in issued),
                  tail_censored=sum(r["tail"].get("censored",0) for r in issued),
                  full_support_slots=sum(r["floor"]["full_support"] for r in issued),
                  demand_limited_slots=sum(r["floor"]["demand_limited"] for r in issued),
                  empty_slots=sum(r["floor"]["empty"] for r in issued),
                  approvals=len(approved), approved_compliant=sum(r["compliant"] is True for r in approved),
                  false_approvals=sum(r["compliant"] is False for r in approved),
                  approvals_with_contract_violation=sum(r["valid"] is False for r in approved),
                  verifier_failures=sum(r["theorem_violation"] for r in issued),
                  known_positive_q_tx=sum(r["q_tx"] > 0 for r in rows), positive_q_if=sum(r["q_if"] > 0 for r in rows),
                  protected_new_prb_ttis=sum(r["resource_prb_ttis"].get("0_prb_new",0) for r in rows),
                  protected_retx_prb_ttis=sum(r["resource_prb_ttis"].get("0_prb_retx",0) for r in rows),
                  competing_new_prb_ttis=sum(r["resource_prb_ttis"].get("1_prb_new",0) for r in rows),
                  competing_retx_prb_ttis=sum(r["resource_prb_ttis"].get("1_prb_retx",0) for r in rows),
                  configured_total_prb_ttis=sum(r["total_prb"]*len(OPPORTUNITIES) for r in rows))
    d = counts
    metrics = {"validity_per_issued": (d["valid"], d["issued"]),
               "joint_bad_issue": (d["invalid_issued"],n),
               "coverage": (d["approved_compliant"],d["compliant"]),
               "joint_false_approval": (d["false_approvals"],n),
               "false_approval_among_noncompliant": (d["false_approvals"],d["noncompliant"]),
               "noncompliant_given_approval": (d["false_approvals"],d["approvals"])}
    rates = {k: {"n": x, "N": y, "rate": x/y if y else None,
                 "ci95": interval(x,y) if inference else None} for k,(x,y) in metrics.items()}
    return {"counts": counts, "rates": rates}


def check_panel(rows, expected=None):
    seen, ids = set(), set()
    for row in rows:
        i = row["id"]
        if i in ids:
            raise ValueError(f"Duplicate panel row id {i}")
        ids.add(i)
        seed = row["ns3_run"]
        if seed is not None:
            if seed in seen:
                raise ValueError("Repeated simulation RNG run within panel")
            seen.add(seed)
    if expected is not None:
        assert len(rows) == expected, (len(rows),expected)
    return seen


def safe_number(value):
    return value if math.isfinite(value) else None


def calibrate(rows):
    check_panel(rows, CFG["expected"]["cal"])
    scored = [(row, score(row)) for row in rows]
    groups = {"primary": scored, "distance_le_360": [(row,s) for row,s in scored if conditional_distance(row)]}
    learn = {}
    for name, group in groups.items():
        evaluated = [s for _,s in group]
        rank, result = conformal(evaluated, ALPHA)
        learn[name] = dict(n=len(group),rank=rank,chosen_index=safe_number(result),
                           pair=LADDER[result] if math.isfinite(result) else None,
                           histogram=dict(Counter(str(s) for s in evaluated)))
    return learn, [{ "id":row["id"], "score":safe_number(s), "scope_distance_le_360":conditional_distance(row)}
                   for row,s in scored]


def static_specs():
    return {f"static_{k}_{l}":(k,l) for k,l in itertools.product(FLOORS,TAILS)}


def details(rows, calibrators):
    for row in rows:
        specs = static_specs()
        specs["fixed_sys1"] = tuple(CFG["nominal"][key] for key in ("k","tail_ms"))
        guarded = {f"guarded_{item['k']}_{item['tail_ms']}": (item["k"],item["tail_ms"])
                   for item in CFG["guarded_planning"]}
        for name,pair in guarded.items():
            specs[name] = pair if eligibility_guard(row) else None
        specs["joint_primary"] = calibrators["primary"]["pair"]
        specs["joint_distance_le_360"] = calibrators["distance_le_360"]["pair"] if conditional_distance(row) else None
        for d in CFG["deadline_ms"]:
            by_decision = {name:assess(row,d,pair) for name,pair in specs.items()}
            lattice = list(static_specs())
            valid_only = [by_decision[name] for name in lattice if by_decision[name]["valid"]]
            choice = min(valid_only,key=lambda rec:math.inf if rec["bound"] is None else rec["bound"]) if valid_only else assess(row,d,None)
            by_decision["retrospective_valid_lattice"] = choice
            pair = replay_pair(row)
            by_decision["retrospective_submit_replay"] = assess(row,d,pair,diagnostic=True)
            common = {key: row.get(key) for key in ("id","distance","distance_m","protected_distance_m",
                                                    "rate","background","prefill","ns3_run","path","csv","sha256","total_prb","bandwidth","topology","scheduler")}
            for name,item in by_decision.items():
                yield {**common,"deadline":d,"arm":name,"q_tx":row["q_tx"],"q_if":row["q_if"],
                       "scope_distance_le_360":conditional_distance(row),
                       "issues":row["issues"],"resource_prb_ttis":row["resource_prb_ttis"],**item}


def write_json(path, data):
    with path.open("x",encoding="utf-8") as file:
        json.dump(data,file,indent=2)
        file.write("\n")


def write_jsonl(path, data):
    with path.open("x",encoding="utf-8") as file:
        for row in data:
            file.write(json.dumps(row,separators=(",",":"))+"\n")


def prepare(cli,manifest):
    rows = list(read_native(cli.native_root, manifest, cli.capture_stop_ms))
    return rows, digest(manifest)


def remember_checksums(output, names):
    with (output / "result.sha256").open("x",encoding="utf-8") as file:
        for name in names:
            file.write(f"{digest(output/name)}  {name}\n")


def write_frontier_csv(output,summaries):
    fields = ["panel","deadline","arm","episodes","issued","valid","invalid_issued","compliant",
              "approved_compliant","false_approvals","approvals_with_contract_violation","verifier_failures"]
    with (output/"frontier.csv").open("x",encoding="utf-8",newline="") as file:
        out = csv.DictWriter(file,fieldnames=fields)
        out.writeheader()
        for table in summaries:
            fields_counts = {k:table[k] for k in fields[:3]}
            fields_counts.update({k:table["counts"][k] for k in fields[3:]})
            out.writerow(fields_counts)


def verify_local_lock():
    for line in (ROOT / "lock.sha256").read_text().splitlines():
        sha,name = line.split(maxsplit=1)
        assert digest(ROOT/name) == sha, name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=["calibrate","evaluate"])
    parser.add_argument("--native-root",required=True,type=Path)
    parser.add_argument("--cal",type=Path)
    parser.add_argument("--heldout",type=Path)
    parser.add_argument("--shift",type=Path)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--calibrator",type=Path)
    parser.add_argument("--capture-stop-ms",type=int,default=460)
    cli = parser.parse_args()
    verify_local_lock()
    if cli.action == "calibrate":
        assert cli.cal is not None
        rows,capture_hash = prepare(cli,cli.cal)
        learn,scores = calibrate(rows)
        cli.output.mkdir()
        target = cli.output/"calibrators.json"
        runs = sorted(row["ns3_run"] for row in rows)
        write_json(target,{"manifests":{"cal":capture_hash},"config_sha256":digest(ROOT/"config.json"),
                           "source_lock_sha256":digest(ROOT/"lock.sha256"),
                           "runs":runs,"methods":learn})
        write_jsonl(cli.output/"calibration_scores.jsonl",scores)
        remember_checksums(cli.output,("calibrators.json","calibration_scores.jsonl"))
        print(json.dumps(learn))
        return
    assert cli.calibrator is not None and cli.heldout is not None
    calibration = json.loads(cli.calibrator.read_text())
    assert calibration["config_sha256"] == digest(ROOT/"config.json")
    assert calibration["source_lock_sha256"] == digest(ROOT/"lock.sha256")
    data = {"heldout":prepare(cli,cli.heldout)}
    if cli.shift:
        data["shift"] = prepare(cli,cli.shift)
    used_runs = set(calibration["runs"])
    for panel,(rows,_) in data.items():
        new = check_panel(rows,CFG["expected"].get(panel))
        assert not used_runs & new
        used_runs.update(new)
    cli.output.mkdir()
    all_tables = []
    metadata = dict(calibrator_sha256=digest(cli.calibrator), manifests={}, assets={})
    for panel,(rows,source_hash) in data.items():
        records = list(details(rows,calibration["methods"]))
        metadata["manifests"][panel] = source_hash
        metadata["assets"][panel] = {r["id"]:r["sha256"] for r in rows}
        grouped = {}
        for record in records:
            grouped.setdefault((record["arm"],record["deadline"]),[]).append(record)
        for (arm,d),subset in grouped.items():
            infer = panel == "heldout"
            table = aggregate(subset,inference=infer)
            all_tables.append(dict(panel=panel,deadline=d,arm=arm,**table))
            if arm == "joint_distance_le_360":
                inside = [r for r in subset if r["scope_distance_le_360"]]
                all_tables.append(dict(panel=panel,deadline=d,arm=arm+"_stratum_only",**aggregate(inside,inference=infer)))
        write_jsonl(cli.output/f"{panel}_decisions.jsonl",records)
    write_json(cli.output/"report.json", {"metadata":metadata,"frontier":all_tables})
    write_frontier_csv(cli.output,all_tables)
    remember_checksums(cli.output,["report.json","frontier.csv",*[f"{p}_decisions.jsonl" for p in data]])
    print(json.dumps([t for t in all_tables if t["deadline"]==PRIMARY and
                      t["arm"] in {"fixed_sys1","joint_primary","joint_distance_le_360",
                                  "retrospective_submit_replay"}]))


if __name__ == "__main__":
    main()

"""Native E1/E2 on fixed SYS1 contract with independently tracked resources."""
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
from statistics import mean
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "2026-12-07_huong3_long_paper"))
from experiment_v2 import close_intervals, interval_matrix, misses_bound

CFG = json.loads((ROOT / "config.json").read_text())
SERVICE = CFG["service"]
START, END, HORIZON = (SERVICE[name] for name in ("start_ms", "end_ms", "last_opportunity_ms"))
FLOOR = SERVICE["floor_sdu"]
LAG = SERVICE["tau_ms"]
DEADLINES = SERVICE["deadlines_ms"]
MS = 1_000_000
UNIT = CFG["simulator"]["sdu_bytes"]
UDP = CFG["simulator"]["udp_bytes"]


def counts_by_window(times, begin, end):
    return sum(begin * MS <= t < end * MS for t in times)


def read_and_score(row):
    raw = (ROOT / row["path"]).read_bytes()
    stderr = (ROOT / row["stderr"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == row["sha256"]
    assert hashlib.sha256(stderr).hexdigest() == row["stderr_sha256"]
    common = {k:row[k] for k in ("id","treatment","topology","distance","rate","background","prefill",
                                "replicate","total_prb","ns3_seed","ns3_run")} if "replicate" in row else row
    if row["return_code"]:
        return dict(common, status="CAPTURE_FAILURE")
    manifest = csv.DictReader(io.StringIO(raw.decode()))
    plan, tx, ing, last_tx, received, waiting, drop, other_tx, other_rx = ({ } for _ in range(9))
    submitted_by_ns, dci = Counter(), defaultdict(Counter)
    resources = defaultdict(Counter)
    pending_bytes, bsr_checks, previous_ns = 0, 0, 0
    events = 0
    for event in manifest:
        events += 1
        k = event["kind"]
        t, p, role, value = [int(event[n]) for n in ("t_ns","seq","site","bytes")]
        assert t >= previous_ns
        previous_ns = t
        if k == "plan":
            assert p not in plan and t == 0
            plan[p] = value
        elif k == "tx":
            assert value == UDP and p not in tx
            tx[p] = t
        elif k == "bg_tx":
            assert value == UDP and p not in other_tx
            other_tx[p] = t
        elif k == "bg_rx":
            assert value == UDP and p in other_tx and p not in other_rx
            other_rx[p] = t
        elif k == "ing":
            assert value == UNIT and p not in ing and tx[p] < t and t % MS != 0
            ing[p] = t
            waiting[p] = value
            pending_bytes += value
        elif k == "piece":
            assert p == next(iter(waiting)) and 0 < value <= waiting[p]
            assert t % MS == 0
            waiting[p] -= value
            pending_bytes -= value
            if waiting[p] == 0:
                last_tx[p] = t
                submitted_by_ns[t] += 1
                del waiting[p]
        elif k == "drop":
            assert p not in drop and waiting[p] == value == UNIT
            drop[p] = t
            pending_bytes -= waiting.pop(p)
        elif k == "bsr":
            assert value == pending_bytes + 2 * len(waiting)
            bsr_checks += 1
        elif k == "reassemble":
            assert p in last_tx and p not in received and last_tx[p] <= t and value == UNIT
            received[p] = t
        elif k == "rx":
            assert p in received and received[p] == t
        elif k in ("dci_new", "dci_retx"):
            assert role in (0,1,2)
            if role == 0:
                dci[t][k] += value
        elif k in ("prb_new","prb_retx"):
            assert role in (0,1,2)
            resources[t][role,k,p] += value
        else:
            assert k in ("mac","pdu","overhead"), k
    assert events == row["rows"] and set(ing) == set(tx)
    start_time = START * MS
    stop_time = row["stop_ms"] * MS
    arrived = {p:t for p,t in ing.items() if start_time <= t < END * MS}
    n = len(arrived)
    actual_counts = Counter(t // MS for t in arrived.values())
    expected = [plan.get(s,0) for s in range(START,END)]
    arrival_valid = list(actual_counts[s] for s in range(START,END)) == expected
    q_tx = [p for p,t in ing.items() if t <= start_time < last_tx.get(p, stop_time)
            and not drop.get(p,stop_time) <= start_time]
    q_if = [p for p,t in last_tx.items() if t <= start_time < received.get(p,stop_time)]
    asymmetry = Counter()
    op_rows = []
    slots = 0
    for s in range(START+1,HORIZON+1):
        t = s * MS
        q = sum(a < t <= last_tx.get(p, stop_time) and t <= drop.get(p, stop_time) for p,a in ing.items())
        need = min(FLOOR,q)
        completed_work = submitted_by_ns[t]
        assert completed_work <= q
        new = dci[t]["dci_new"]
        retx = dci[t]["dci_retx"]
        if need:
            slots += 1
        if completed_work < need:
            deficit = "no_new_retx_only" if retx and not new else "no_assignment" if not new else (
                "new_grant_below_guard" if new < 540*need else "new_grant_at_least_guard")
            asymmetry[deficit] += 1
        op_rows.append([s,q,completed_work,new,retx])
    floor_violation = sum(asymmetry.values())
    pipeline = {*q_if, *(p for p,t in last_tx.items() if start_time < t <= HORIZON * MS)}
    no_completion = sum(p not in received and last_tx[p] + LAG*MS <= stop_time for p in pipeline)
    censor = sum(p not in received and last_tx[p] + LAG*MS > stop_time for p in pipeline)
    observed_late = sum(received[p]-last_tx[p] > LAG*MS for p in pipeline if p in received)
    tail_violations = observed_late + no_completion
    episode_drops = sum(start_time <= t <= HORIZON*MS for t in drop.values())
    premises = bool(arrival_valid and not floor_violation and not tail_violations and not episode_drops and not censor)
    rbg_by_role = Counter()
    all_granted_slots_by_cell = Counter()
    for s in range(START,HORIZON):
        items = resources[s*MS]
        n_cells = 1 if row["topology_shared"] else 2
        totals = [sum(v for (role,kind,c),v in items.items() if c == ix) for ix in range(n_cells)]
        for i, total in enumerate(totals):
            assert total <= row["bandwidth"]
            all_granted_slots_by_cell[i] += (total > 0)
        for (role,kind,_), v in items.items():
            rbg_by_role[f"{role}_{kind}"] += v
    p = [0]
    for z in expected:
        p.append(p[-1]+z)
    arr = close_intervals(interval_matrix(len(expected),lambda u,v: p[v]-p[u]))
    decisions = {}
    for d in DEADLINES:
        assert all(a + d*MS <= stop_time for a in arrived.values())
        miss = sum(received.get(p,stop_time+1)-a > d*MS for p,a in arrived.items())
        assert d>LAG
        bound = misses_bound(arr, [FLOOR]*(HORIZON-START), len(q_tx), d-LAG)[0]
        late_stage_1 = sum(last_tx.get(p,stop_time) > (a//MS+d-LAG)*MS for p,a in arrived.items())
        if premises:
            assert miss <= late_stage_1 <= bound, (row["path"],d,miss,late_stage_1,bound)
        ok = miss*20 <= n
        got = p[-1]>0 and bound*20<=p[-1]
        decisions[d] = dict(miss=miss,bound=bound,compliant=ok,approve=got,
                            false_approve=bool(got and not ok),true_approve=bool(got and ok))
    native_shortlist = dict(status="SCORED", q_tx=len(q_tx),q_if=len(q_if),eligible=n,
                            backlog_opportunities=slots,floor_violations=floor_violation,
                            floor_violations_by_dci_type=dict(asymmetry),tail_censor=censor,
                            tail_packets=len(pipeline),tail_violations=tail_violations,
                            lag_after_reassembly=observed_late,lag_missing_reassembly=no_completion,
                            eligible_never_submitted=sum(p not in last_tx for p in arrived),
                            eligible_missing_reassembly=sum(p not in received for p in arrived),
                            episode_drops=episode_drops,bsr_checks=bsr_checks)
    native_shortlist.update(dict(valid_on_trace=premises,arrival_valid=arrival_valid,decisions=decisions,
        background_offer_68ms=counts_by_window(other_tx.values(),START,HORIZON)*UDP,
        target_offer_68ms=counts_by_window(tx.values(),START,HORIZON)*UDP,
        background_rx_68ms=counts_by_window(other_rx.values(),START,HORIZON)*UDP,
        target_rx_68ms=counts_by_window(received.values(),START,HORIZON)*UDP,
        prb_by_role=dict(rbg_by_role),prb_denominator=(HORIZON-START)*row["total_prb"],
        target_cells_idle_ticks=HORIZON-START-all_granted_slots_by_cell[0],
        opportunities=op_rows))
    return dict(common,**native_shortlist)


def summarize(rows):
    r = [x for x in rows if x["status"]=="SCORED"]
    metrics = ("q_tx","q_if","eligible","backlog_opportunities","floor_violations","tail_packets",
               "tail_violations","tail_censor","lag_after_reassembly","lag_missing_reassembly",
               "eligible_never_submitted","eligible_missing_reassembly","episode_drops","bsr_checks",
               "valid_on_trace","arrival_valid","prb_denominator","target_cells_idle_ticks")
    out = dict(attempted=len(rows),scored=len(r),**{k:sum(z[k] for z in r) for k in metrics})
    out["nonzero_q_tx"] = sum(z["q_tx"]>0 for z in r)
    out["nonzero_q_if"] = sum(z["q_if"]>0 for z in r)
    out["floor_violator_episodes"] = sum(z["floor_violations"]>0 for z in r)
    out["tail_violator_episodes"] = sum(z["tail_violations"]>0 for z in r)
    if r:
        out["q_range"] = [[min(z[k] for z in r),max(z[k] for z in r)] for k in ("q_tx","q_if")]
        for role in ("target","background"):
            for m in ("offer","rx"):
                out[f"{role}_{m}_Mbps"] = mean(z[f"{role}_{m}_68ms"] for z in r)*8/(1000*(HORIZON-START))
    out["prb_by_role"] = dict(sum((Counter(z["prb_by_role"]) for z in r), Counter()))
    out["floor_violations_by_dci"] = dict(sum((Counter(z["floor_violations_by_dci_type"]) for z in r),Counter()))
    out["deadlines"] = {d:{k:sum(z["decisions"][d][k] for z in r) for k in
                           ("compliant","true_approve","false_approve","miss")} for d in DEADLINES}
    return out


def comparisons(split,data):
    pair_data = defaultdict(dict)
    for r in data:
        if r["status"]=="SCORED":
            key = (r["id"],) if split=="e1" else (r["id"],r["treatment"])
            code = r["treatment"] if split=="e1" else r["topology"]
            pair_data[key][code] = r
    contrasts = [("control","a_fading"),("control","b_errors"),("b_errors","c_harq"),("c_harq","d_all")] if split=="e1" else [
        ("shared25","shared50"),("shared50","reserved50")]
    result = {}
    for first,second in contrasts:
        key = f"{first}→{second}"
        for treatment in (("all",) if split=="e1" else ("control","d_all")):
            both = [(x[first],x[second]) for k,x in pair_data.items()
                    if first in x and second in x and (treatment=="all" or k[1]==treatment)]
            summary = {"pairs":len(both)}
            for m in ("floor_violations","tail_violations"):
                d = [b[m]-a[m] for a,b in both]
                summary[m] = dict(increase=sum(x>0 for x in d),decrease=sum(x<0 for x in d),equal=sum(x==0 for x in d),
                                  total_delta=sum(d))
            d = 12
            compliances = [(a["decisions"][d]["compliant"],b["decisions"][d]["compliant"]) for a,b in both]
            summary["switch_at_12ms"] = {"lost":sum(x and not y for x,y in compliances),
                                        "gained":sum(y and not x for x,y in compliances)}
            result[f"{key}/{treatment}"]=summary
    return result


def main(split):
    manifest = json.loads((ROOT/split/"manifest.json").read_text())
    cases = [read_and_score(x) for x in manifest]
    with (ROOT/f"scored_{split}.jsonl").open("x") as out:
        for x in cases:
            out.write(json.dumps(x,separators=(",",":"))+"\n")
    groups = defaultdict(list)
    for x in cases:
        key = x["treatment"] if split=="e1" else f"{x['treatment']}/{x['topology']}"
        groups[key].append(x)
    status = {mode:summarize(rows) for mode,rows in groups.items()}
    stratified = defaultdict(list)
    for r in cases:
        k1 = r["treatment"] if split=="e1" else f"{r['treatment']}/{r['topology']}"
        for var in ("distance","rate","background","prefill"):
            stratified[k1,var,r[var]].append(r)
    result = dict(arms=status,contrasts=comparisons(split,cases),
                  stratified={"/".join(map(str,ks)):summarize(vs) for ks,vs in stratified.items()})
    with (ROOT/f"summary_{split}.json").open("x") as out:
        json.dump(result,out,indent=2)
        out.write("\n")
    for k,v in status.items():
        print(k, "complete",v["scored"],"floor",v["floor_violations"],"/",v["backlog_opportunities"],"tail",
              v["tail_violations"],"/",v["tail_packets"],"D=12ms",v["deadlines"][12])


if __name__=="__main__":
    main(sys.argv[1])

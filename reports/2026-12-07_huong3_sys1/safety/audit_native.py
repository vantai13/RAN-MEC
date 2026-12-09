"""Read native packet events directly and check floors and decisions independently."""
import csv
import hashlib
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiment"
MS = 1_000_000
EPOCH = 320
STOP = 368
D_SET = (8, 12, 20)
TAIL = 3
FLOOR = 2


def read_episode(item):
    raw = EXP / item["path"]
    with raw.open("rb") as file:
        assert hashlib.file_digest(file, "sha256").hexdigest() == item["sha256"], raw
    incoming, completion, bytestotal, submitted, dropped = {}, {}, Counter(), {}, {}
    planned = Counter()
    with raw.open(newline="") as source:
        for x in csv.DictReader(source):
            event = x["kind"]
            ts, ident, size = (int(x[k]) for k in ("t_ns", "seq", "bytes"))
            if event == "plan":
                planned[ident] += size
            elif event == "ing":
                assert ident not in incoming
                incoming[ident] = ts, size
            elif event == "piece":
                assert ident in incoming
                bytestotal[ident] += size
                assert bytestotal[ident] <= incoming[ident][1]
                if bytestotal[ident] == incoming[ident][1]:
                    assert ident not in submitted
                    submitted[ident] = ts
            elif event == "reassemble":
                assert ident in submitted and ident not in completion
                completion[ident] = ts
            elif event == "drop":
                dropped[ident] = ts
    return incoming, completion, submitted, dropped, planned


def explicit_slot_deadline(arrivals, initial, d, nominal_floor=FLOOR):
    """Actual FIFO for an exact advertised input under the nominal floor."""
    stream = [None]*initial
    next_packet = misses = 0
    for i in range(len(arrivals)+d-1):
        if i<len(arrivals):
            stream.extend([i]*arrivals[i])
        up_to = min(next_packet+nominal_floor,len(stream))
        misses += sum(t is not None and i>=t+d for t in stream[next_packet:up_to])
        next_packet = up_to
    return misses + sum(t is not None for t in stream[next_packet:])


def independent_certificate(arrivals, capacity, initial, deadline):
    """Reference over exact planning counts using interval aggregation."""
    n = len(arrivals)
    ap = [0, *itertools.accumulate(arrivals)]
    sp = [0, *itertools.accumulate(capacity)]
    cohort = []
    for t in range(n):
        left = [initial + ap[t+1] - sp[t]]
        left += [ap[t+1]-ap[u]-(sp[t]-sp[u]) for u in range(t+1)]
        past = max(left)
        z = min(arrivals[t],max(0,past-sp[t+deadline]+sp[t]))
        cohort.append(z)
    zp = [0,*itertools.accumulate(cohort)]
    dp = [0]
    for v in range(1,n+1):
        dp.append(min(dp[u]+min(zp[v]-zp[u],ap[v]-ap[u]) for u in range(v)))
    return dp[-1]


def analyze(item):
    incoming, completion, submitted, dropped, planned = read_episode(item)
    zero = EPOCH*MS
    active = {k for k,(t,_) in incoming.items() if zero <= t < STOP*MS}
    before = {k for k,(t,_) in incoming.items() if t<=zero}
    concurrent = sum(t%MS == 0 for k,(t,_) in incoming.items() if k in active)
    initial = sum(submitted.get(k,sys.maxsize)>zero and dropped.get(k,sys.maxsize)>zero for k in before)
    inflight = sum(submitted.get(k,sys.maxsize)<=zero and completion.get(k,sys.maxsize)>zero for k in before)
    observed_arr = Counter(incoming[k][0]//MS for k in active)
    schedules = [planned[t] for t in range(EPOCH,STOP)]
    arrived_as_planned = [observed_arr[t] for t in range(EPOCH,STOP)] == schedules
    left = Counter(submitted.values())
    floor_shortfall = censored = busy = partial_opportunities = 0
    for ms in range(EPOCH+1, STOP+max(D_SET)+1):
        ts = ms*MS
        queued = sum(t<ts and submitted.get(k,sys.maxsize)>=ts and dropped.get(k,sys.maxsize)>=ts
                     for k,(t,_) in incoming.items())
        if queued:
            busy += 1
            floor_shortfall += (left[ts] < min(queued,FLOOR))
            partial_opportunities += queued < FLOOR
        else:
            censored += 1
    existing = active | {k for k in before if completion.get(k,sys.maxsize)>zero}
    no_final_submission = sum(k not in submitted for k in existing)
    no_reassembly_after_submission = sum(k in submitted and k not in completion for k in existing)
    observed_tail_exceeded = sum(k in completion and completion[k]-submitted[k]>TAIL*MS
                                 for k in existing)
    tracked_tail = [completion[k]-submitted[k] for k in active if k in submitted and k in completion]
    tx_order = sorted((submitted[k],incoming[k][0],k) for k in active if k in submitted)
    fifo_pairs = [(incoming[k][0],k) for _,_,k in tx_order]
    fifo = all(x <= y for x,y in zip(fifo_pairs,fifo_pairs[1:]))
    result = {"id":item["id"],"mode":item["mode"],"n":len(active),"q_tx":initial,"q_flight":inflight,
              "simultaneous_ingress":concurrent,"planned_matches_ingress":arrived_as_planned,
              "floor_shortfalls":int(floor_shortfall),"empty_opportunities":int(censored),"backlogged_opportunities":busy,
              "light_backlogged_opportunities":int(partial_opportunities),
              "no_final_submission":no_final_submission,
              "no_reassembly_after_submission":no_reassembly_after_submission,
              "observed_tail_exceeded":observed_tail_exceeded,
              "max_tail_ns":max(tracked_tail) if tracked_tail else None,"fifo_tx":fifo,
              "drops":len(active.intersection(dropped)),"deadlines":{}}
    exact_actual_arrivals=[observed_arr[t] for t in range(EPOCH,STOP)]
    observed_completed=[left[ms*MS] for ms in range(EPOCH+1,STOP+max(D_SET)+1)]
    for d in D_SET:
        late = sum(completion.get(k,sys.maxsize)>incoming[k][0]+d*MS for k in active)
        adjusted=d-TAIL
        observed_tx_bound=independent_certificate(exact_actual_arrivals,observed_completed,initial,adjusted)
        bound=independent_certificate(schedules,[FLOOR]*(len(schedules)+adjusted-1),initial,adjusted)
        literal=explicit_slot_deadline(schedules,initial,adjusted)
        assert bound==literal, (item["mode"],item["id"],d,bound,literal)
        result["deadlines"][str(d)] = {
            "native_misses":late, "native_compliant":20*late<=len(active),
            "advertised_bound":bound,"nominal_approve":20*bound<=sum(schedules),
            "hindsight_tx_bound":observed_tx_bound,
        }
    return result


def summarize(rows):
    result={}
    for mode, group in itertools.groupby(sorted(rows,key=lambda r:r["mode"]),key=lambda r:r["mode"]):
        values=list(group)
        joint_fields=("floor_shortfalls","backlogged_opportunities","empty_opportunities",
                      "no_final_submission","no_reassembly_after_submission","observed_tail_exceeded","drops")
        summary={"cases":len(values), "planned_matches_ingress":sum(r["planned_matches_ingress"] for r in values),
                 "fifo_tx":sum(r["fifo_tx"] for r in values),
                 **{k:sum(r[k] for r in values) for k in joint_fields},"metrics":{}}
        for d in map(str,D_SET):
            status=[r["deadlines"][d] for r in values]
            summary["metrics"][d] = {"compliant":sum(r["native_compliant"] for r in status),
              "true_approve":sum(r["native_compliant"] and r["nominal_approve"] for r in status),
              "false_approve":sum(not r["native_compliant"] and r["nominal_approve"] for r in status)}
        result[mode]=summary
    return result


def main():
    manifest=json.loads((EXP/"manifest.json").read_text())
    if isinstance(manifest,dict):
        manifest=manifest["episodes"]
    rows=[analyze(x) for x in manifest]
    data={"independent_summary":summarize(rows),"episodes":rows}
    with (ROOT/"safety/native_independent.json").open("x") as file:
        json.dump(data,file,indent=2)
        file.write("\n")
    print(json.dumps(data["independent_summary"],indent=2))


if __name__=="__main__":
    main()

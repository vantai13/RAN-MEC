"""Verifier-independent packet, stage and scheduler-opportunity replay."""
import csv
import hashlib
from collections import Counter
from itertools import accumulate
from pathlib import Path

NS_MS = 1_000_000
START, STOP, LAST_NATIVE_OPP = 320, 368, 388


def event_replay(source: Path, expected_sha: str):
    arrival = {}
    tx_complete = {}
    delivered = {}
    drop = {}
    sent_bytes = Counter()
    plan = Counter()
    grant = Counter()
    competitor_bytes = Counter()
    with source.open("rb") as handle:
        assert hashlib.file_digest(handle, "sha256").hexdigest() == expected_sha, source
    with source.open(newline="") as handle:
        for entry in csv.DictReader(handle):
            kind=entry["kind"]
            t, sid, value=map(int,(entry["t_ns"],entry["seq"],entry["bytes"]))
            if kind=="plan":
                plan[sid] += value
            elif kind=="ing":
                assert sid not in arrival
                arrival[sid] = (t,value)
            elif kind=="piece":
                assert sid in arrival
                sent_bytes[sid] += value
                assert sent_bytes[sid] <= arrival[sid][1]
                if sent_bytes[sid] == arrival[sid][1]:
                    assert sid not in tx_complete
                    tx_complete[sid] = t
            elif kind=="reassemble":
                assert sid not in delivered
                assert sid in tx_complete and tx_complete[sid] <= t
                delivered[sid]=t
            elif kind=="drop":
                drop[sid]=t
            elif kind=="mac":
                grant[t] += value
            elif kind=="bg_rx":
                competitor_bytes[t] += value
    return arrival,tx_complete,delivered,drop,plan,grant,competitor_bytes


def from_events(source: Path, checksum: str):
    ingress,tx,rx,drop,plan,_,background=event_replay(source,checksum)
    at=START*NS_MS
    into=tuple(i for i,(t,_) in ingress.items() if at<=t<STOP*NS_MS)
    old=tuple(i for i,(t,_) in ingress.items() if t<at)
    qtx=sum(tx.get(i,float("inf"))>at and drop.get(i,float("inf"))>at for i in old)
    qif=sum(tx.get(i,float("inf"))<=at<rx.get(i,float("inf")) for i in old)
    epoch_slots=range(START+1,LAST_NATIVE_OPP+1)
    by_tx=Counter(tx.values())
    support,submitted=[],[]
    for t in epoch_slots:
        sink=t*NS_MS
        support.append(sum(a<sink<=min(tx.get(i,float("inf")),drop.get(i,float("inf")))
                           for i,(a,_) in ingress.items()))
        submitted.append(by_tx[sink])
    qif_ids=[i for i in old if tx.get(i,float("inf"))<=at<rx.get(i,float("inf"))]
    stage_ids={i for i,t in tx.items() if at<t<=LAST_NATIVE_OPP*NS_MS} | set(qif_ids)
    stage_lag=[rx.get(i,float("inf"))-tx[i] for i in stage_ids]
    n=len(into)
    truth={d:sum(rx.get(i,float("inf"))>ingress[i][0]+d*NS_MS for i in into) for d in (8,12,20)}
    arrived=Counter(ingress[i][0]//NS_MS for i in into)
    return {"n":n,"qtx":qtx,"qif":qif,"n_stage":len(stage_ids),
            "initial_qif":qif_ids,"min_whole_supported":max((k for k in range(4)
                    if all(x>=min(q,k) for q,x in zip(support,submitted,strict=True))),default=0),
            "maximum_tail_ns":max(stage_lag,default=0),"stage_lag":stage_lag,
            "backlogged":sum(q>0 for q in support),"unobserved_completions":sum(i not in rx for i in into),
            "stage1_drops":sum(at<=t<=LAST_NATIVE_OPP*NS_MS for t in drop.values()),
            "floor2_shortfalls":sum(x<min(q,2) for q,x in zip(support,submitted,strict=True)),
            "misses":truth,"compliant":{d:20*m<=n for d,m in truth.items()},
            "plan":tuple(plan[i] for i in range(START,STOP)),
            "plan_matches":all(plan[i]==arrived[i] for i in range(START,STOP)),
            "service_observed":submitted,"backlogs":support,
            "competitor_payload_bytes":sum(v for t,v in background.items()
                                           if START*NS_MS<=t<STOP*NS_MS)}


def literal_fifo(arrivals, initial, service, effective_deadline):
    """Recompute the exact-arrival certificate via literal queue service."""
    queue=[None]*initial
    next_packet=misses=0
    for t,s in enumerate(service[:len(arrivals)+effective_deadline-1]):
        if t<len(arrivals):
            queue.extend([t]*arrivals[t])
        end=min(len(queue),next_packet+s)
        misses += sum(start is not None and t>=start+effective_deadline for start in queue[next_packet:end])
        next_packet=end
    return misses+sum(start is not None for start in queue[next_packet:])


def partition_bound(arrivals, initial, service, effective_deadline):
    """Independently implement interval form for equality on exact profile inputs."""
    arrivals_prefix=tuple(accumulate(arrivals,initial=0))
    service_prefix=tuple(accumulate(service,initial=0))
    cap=[]
    for t in range(len(arrivals)):
        workload=max([initial+arrivals_prefix[t+1]-service_prefix[t]]+
                     [arrivals_prefix[t+1]-arrivals_prefix[u]+service_prefix[u]-service_prefix[t]
                      for u in range(t+1)])
        interval=service_prefix[t+effective_deadline]-service_prefix[t]
        cap.append(min(arrivals[t],max(0,workload-interval)))
    dp=[0]
    for v in range(1,len(arrivals)+1):
        dp.append(min(dp[u]+min(arrivals_prefix[v]-arrivals_prefix[u],sum(cap[u:v])) for u in range(v)))
    return dp[-1]

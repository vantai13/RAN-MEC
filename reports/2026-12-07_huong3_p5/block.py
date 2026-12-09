"""P5 calibrated block service certificate for the protected FIFO model."""
import argparse
import hashlib
import itertools
import json
import math
import random
import struct
import sys
from collections import defaultdict
from functools import cache
from pathlib import Path

import numpy as np
from numba import njit

ROOT = Path(__file__).resolve().parent
BASE = ROOT.with_name("2026-12-07_huong3_long_paper")
sys.path.insert(0, str(BASE))
from experiment_v2 import (HEADER, HORIZON, SCORED, SLOT, adaptive_stops, bin_values,
                           close_intervals, make_case, packet_misses, raw_arrival_envelope)

P5 = json.loads((ROOT / "config.json").read_text())
ARMS = ("slot", "block", "cap", "cap_free")


def digest(path):
    with (ROOT / path).open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def verify(name):
    for line in (ROOT / name).read_text().splitlines():
        sha, path = line.split(maxsplit=1)
        assert digest(path) == sha, path


def save(name, obj):
    with (ROOT / name).open("x") as file:
        json.dump(obj, file, indent=2)
        file.write("\n")


def load(name):
    return json.loads((ROOT / name).read_text())


def make_plan(stage, number):
    """Use disjoint deterministic streams for planning and realized service."""
    k = P5[f"{stage}_index_base"] + number
    rng = random.Random(P5[f"{stage}_seed"] + number)
    args = [rng.choice(P5[key]) for key in ("families", "loads", "margins", "radii")]
    return make_case(k, *args, 0, "holdout")


def make_observation(case, stage, number):
    rng = random.Random(P5[f"{stage}_seed"] * 100000 + number)
    fade = rng.randrange(4) == 0
    onset = rng.randrange(5, HORIZON - 7)
    duration = rng.randrange(2, 7)
    capacity = [max(0, v + rng.randrange(-2,2) - 2 * (fade and onset <= t < onset + duration))
                for t,v in enumerate(case["floor"])]
    return capacity


def placement(case, byte_budget, arm):
    radio = (byte_budget - HEADER.size * 2) // SLOT.size - P5["edge_records"]
    if arm == "slot":
        return tuple(bin_values(case["floor"], adaptive_stops(case["floor"], radio, case["phase"],
                           False, HORIZON), False)), None
    hard_cap = max(case["floor"]) + 1 if arm in ("cap", "cap_free") else None
    count = radio - int(arm == "cap")
    ends = tuple(HORIZON * i // count for i in range(1, count + 1))
    return tuple((v, sum(case["floor"][u:v])) for u, v in zip((0, *ends), ends)), hard_cap


def residual(records, native, arm):
    reduction = 0
    start = 0
    for end, v in records:
        observed = min(native[start:end]) if arm == "slot" else sum(native[start:end])
        reduction = max(reduction, v - observed)
        start = end
    assert start == HORIZON
    return reduction


def calibrate():
    count = P5["calibration_count"]
    rank = math.ceil((count+1)*(P5["alpha_den"]-P5["alpha_num"])/P5["alpha_den"])
    buckets = defaultdict(list)
    paths = []
    for i in range(count):
        plan = make_plan("calibration", i)
        native = make_observation(plan,"calibration",i)
        row = {"id":plan["id"],"native":native,"episode_scores":{}}
        for budget, arm in itertools.product(P5["budgets"],ARMS):
            records, cap = placement(plan,budget,arm)
            val = residual(records,native,arm)
            if cap is not None:
                assert max(native) <= cap
            k = f"{budget}/{arm}"
            buckets[k].append(val)
            row["episode_scores"][k] = val
        paths.append(row)
    save("calibration_raw.json",paths)
    save("calibration.json",{"n":count,"rank":rank,"calibration_sha256":digest("calibration_raw.json"),
                             "margin":{k:sorted(vals)[rank-1] for k,vals in buckets.items()}})


def encode(case, budget, arm, margin):
    records, cap = placement(case,budget,arm)
    records = tuple((end,max(0,value-margin)) for end,value in records)
    body = b"".join(SLOT.pack(*piece) for piece in records)
    if arm=="cap":
        body += SLOT.pack(0,cap)
    # Encode the existing fixed-length header for the RAN.
    from experiment_v2 import encode_header
    data = encode_header(case,0,1)+body
    # The cap-free diagnostic receives the global cap as free side information.
    assert len(data)+HEADER.size+SLOT.size*P5["edge_records"]==budget
    parsed = tuple(SLOT.iter_unpack(data[HEADER.size:]))
    if arm=="cap":
        assert parsed[-1]==(0,cap)
        parsed = parsed[:-1]
    return parsed, cap, data.hex()


def shifted_zero(native,j):
    return [native[i-j] if 0<=i-j<len(native) else 0 for i in range(len(native))]


def expand(records):
    return [value for start,(end,value) in zip((0,*(x for x,_ in records)),records)
            for _ in range(start,end)]


def query_matrix(records,cap,arm,j):
    if arm=="slot":
        prefix = np.concatenate(([0], np.cumsum(shifted_zero(expand(records),j))))
        return prefix[None,:] - prefix[:,None]
    starts = np.array([0, *(end for end,_ in records[:-1])]) + j
    ends = np.array([end for end,_ in records]) + j
    reserve = np.asarray([value for _,value in records])
    assert int(ends[-1]-starts[0])==HORIZON
    t=np.arange(HORIZON+1)
    shared = np.maximum(0,np.minimum(t[None,:,None],ends)-np.maximum(t[:,None,None],starts))
    if cap is None:
        return ((shared==(ends-starts)) * reserve).sum(axis=2)
    assert np.all(reserve<=cap*(ends-starts))
    return np.maximum(0,reserve-cap*((ends-starts)-shared)).sum(axis=2)


@njit
def from_intervals(arr,service,initial,deadline):
    n = len(arr)
    pref=np.zeros(n+1,np.int64)
    out=np.zeros(n+1,np.int64)
    for t in range(n):
        q=initial+arr[0,t+1]-service[0,t]
        for u in range(t+1):
            q=max(q,arr[u,t+1]-service[u,t])
        pref[t+1]=pref[t]+min(arr[t,t+1],max(0,q-service[t,t+deadline]))
    for v in range(1,n+1):
        best=pref[v]
        for u in range(v):
            best=min(best,out[u]+min(arr[u,v],pref[v]-pref[u]))
        out[v]=best
    return out[-1]


@cache
def arrival_table(peaks,rate,burst):
    return np.asarray(close_intervals(raw_arrival_envelope(peaks,rate,burst)))


def evaluate():
    cal=load("calibration.json")
    assert cal["calibration_sha256"]==digest("calibration_raw.json")
    with (ROOT/"evaluation.jsonl").open("x") as file:
        for i in range(P5["evaluation_count"]):
            plan=make_plan("evaluation",i)
            native=make_observation(plan,"evaluation",i)
            actual=shifted_zero(native,plan["offset"])
            native_prefix=np.concatenate(([0],np.cumsum(actual)))
            as_served=native_prefix[None,:]-native_prefix[:,None]
            arr0 = arrival_table(tuple(plan["cap"]),plan["rate"],plan["burst"])
            ep=tuple([max(plan["cap"])]*SCORED)
            arr=arrival_table(ep,plan["rate"],plan["burst"])
            from experiment_v2 import encode_header
            edge_wire=encode_header(plan,3,0)+SLOT.pack(plan["rate"],plan["burst"])+SLOT.pack(SCORED,ep[0])
            initial = plan["backlog"]
            label={}
            for d in P5["deadlines"]:
                late=packet_misses(plan["arrivals"],actual,initial,SCORED,d)
                label[str(d)]={"misses":late,"full_reference":int(from_intervals(arr0,as_served,initial,d))}
                assert label[str(d)]["full_reference"]>=late
            result={}
            for budget, arm in itertools.product(P5["budgets"],ARMS):
                key = f"{budget}/{arm}"
                records,cap,wire = encode(plan,budget,arm,cal["margin"][key])
                valid = residual(records,native,arm)==0 and (cap is None or max(native)<=cap)
                offsets = range(-plan["jitter"],plan["jitter"]+1)
                queries = {j:query_matrix(records,cap,arm,j) for j in offsets}
                q=queries[plan["offset"]]
                assert not valid or np.all(np.triu(q)<=np.triu(as_served))
                bounds = {str(d):max(int(from_intervals(arr,s,initial,d)) for s in queries.values())
                          for d in P5["deadlines"]}
                assert not valid or all(bounds[d]>=x["misses"] for d,x in label.items())
                retained = sum(expand(records)) if arm=="slot" else sum(v for _,v in records)
                result[key]={"bounds":bounds,"valid":valid,"retained_native":retained,"ran_wire":wire,
                             "records":records,"cap":cap}
            row={"id":plan["id"],"plan":plan,"native":native,"labels":label,"methods":result,"edge_wire":edge_wire.hex()}
            file.write(json.dumps(row,separators=(",",":"))+"\n")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("step",choices=("calibrate","evaluate"))
    step=p.parse_args().step
    for f in ("design.sha256","inputs.sha256","source.sha256"):
        verify(f)
    if step=="evaluate":
        verify("calibration.sha256")
    {"calibrate":calibrate,"evaluate":evaluate}[step]()


if __name__=="__main__":
    main()

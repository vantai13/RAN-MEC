"""Independent scalar check and summary of a hash-locked P5 evaluation."""
import csv
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT/"config.json").read_text())
ARMS = ("slot","block","cap","cap_free")
# Reproduce the f18 byte layout without importing the experiment.
HEADER_BYTES = 20
RECORD_BYTES = 4


def rows(name):
    with (ROOT/name).open() as file:
        return [json.loads(line) for line in file]


def contribution(u,v,records,cap,arm,offset):
    total=0
    lower=0
    for upper,value in records:
        inside=max(0,min(v,upper+offset)-max(u,lower+offset))
        size=upper-lower
        if arm=="slot":
            total+=inside*value
        elif cap is None:
            total+=value if inside==size else 0
        else:
            total+=max(0,value-(size-inside)*cap)
        lower=upper
    return total


def partition_check(arr,arrival_rate,burst,records,cap,arm,radius,initial,deadline):
    n=len(arr)
    ps=[0,*itertools.accumulate(arr)]
    cap_sum=lambda u,v:min(ps[v]-ps[u],arrival_rate*(v-u)+burst)
    capped=[[0]*(n+1) for _ in arr]
    for u in range(n):
        for v in range(u+1,n+1):
            capped[u][v]=min([cap_sum(u,v)]+[capped[u][k]+cap_sum(k,v)
                               for k in range(u+1,v)])
    all_scores=[]
    for j in range(-radius,radius+1):
        def s(u,v):
            return contribution(u,v,records,cap,arm,j)
        caps=[]
        for t in range(n):
            residual=max([capped[0][t+1]+initial-s(0,t)]+[capped[u][t+1]-s(u,t)
                         for u in range(t+1)])-s(t,t+deadline)
            caps.append(max(0,min(capped[t][t+1],residual)))
        pp=[0,*itertools.accumulate(caps)]
        best=[0]
        for v in range(1,n+1):
            best.append(min(best[u]+min(capped[u][v],pp[v]-pp[u]) for u in range(v)))
        all_scores.append(best[-1])
    return max(all_scores)


def packet_count(a,capacity,q,d):
    waiting=[None]*q
    complete=late=0
    for i,s in enumerate(capacity):
        if i<len(a):
            waiting.extend([i]*a[i])
        end=min(len(waiting),complete+s)
        for start in waiting[complete:end]:
            if start is not None and i>=start+d:
                late+=1
        complete=end
    return late+sum(start is not None for start in waiting[complete:])


def audit(records):
    validated=rescored=labels=0
    for i,row in enumerate(records):
        plan=row["plan"]
        n=len(row["native"])
        j=plan["offset"]
        observed=[row["native"][t-j] if 0<=t-j<n else 0 for t in range(n)]
        for d in CONFIG["deadlines"]:
            assert packet_count(plan["arrivals"],observed,plan["backlog"],d)==row["labels"][str(d)]["misses"]
            labels+=1
        for key, data in row["methods"].items():
            size,arm=key.split("/")
            budget=int(size)
            assert len(bytes.fromhex(row["edge_wire"]+data["ran_wire"]))==budget
            lower,valid=0,True
            for upper,value in data["records"]:
                actual=row["native"][lower:upper]
                assert 0<=lower<upper<=n
                valid &= value <= (min(actual) if arm=="slot" else sum(actual))
                lower=upper
            assert lower==n
            if data["cap"] is not None:
                valid &= max(row["native"])<=data["cap"]
            assert valid==data["valid"]
            validated+=1
            if i%37==0:
                for d in CONFIG["deadlines"]:
                    bound=partition_check([max(plan["cap"])]*len(plan["cap"]),plan["rate"],plan["burst"],
                               data["records"],data["cap"],arm,plan["jitter"],plan["backlog"],d)
                    assert bound==data["bounds"][str(d)],(i,key,d)
                    rescored+=1
    return {"packet_labels":labels,"episode_contracts":validated,"independent_bounds":rescored}


def analyze(records):
    config=CONFIG
    points=[]
    paired=[]
    stratified=[]
    for size,d in itertools.product(config["budgets"],config["deadlines"]):
        ds=str(d)
        def compliant(row):
            return 20*row["labels"][ds]["misses"]<=sum(row["plan"]["arrivals"])
        safe=[r for r in records if compliant(r)]
        unsafe=[r for r in records if not compliant(r)]
        def approve(row,arm):
            return 20*row["methods"][f"{size}/{arm}"]["bounds"][ds]<=row["plan"]["floor_volume"]
        if not safe or not unsafe:
            assert len(safe)+len(unsafe)==len(records)
        native=sum(sum(row["native"]) for row in records)
        joint_safe=[r for r in safe if all(r["methods"][f"{size}/{a}"]["valid"] for a in ARMS[:3])]
        full=sum(20*r["labels"][ds]["full_reference"]<=r["plan"]["floor_volume"] for r in safe)
        for a in ARMS:
            fields=[x["methods"][f"{size}/{a}"] for x in records]
            violations=sum(not x["valid"] for x in fields)
            false=sum(approve(x,a) for x in unsafe)
            assert all(not approve(x,a) or not x["methods"][f"{size}/{a}"]["valid"] for x in unsafe)
            points.append(dict(bytes=size,deadline=d,method=a,compliant=len(safe),noncompliant=len(unsafe),
                               true_approve=sum(approve(x,a) for x in safe),false_approve=false,
                               violations=violations,n=len(records),joint_valid_compliant=len(joint_safe),
                               joint_valid_approve=sum(approve(x,a) for x in joint_safe),full_reference_true=full,
                               retained_native=sum(e["retained_native"] for e in fields)/native))
            for family in config["families"]:
                members=[x for x in records if x["plan"]["family"]==family]
                stratified.append(dict(bytes=size,deadline=d,method=a,family=family,
                         n=len(members),safe=sum(map(compliant,members)),
                         true_approve=sum(approve(x,a) and compliant(x) for x in members)))
        for a,b in itertools.combinations(ARMS,2):
            for label,panel in (("all_compliant",safe),("compliant_all_primary_contracts_valid",joint_safe)):
                outcomes=[(approve(x,a),approve(x,b)) for x in panel]
                paired.append(dict(bytes=size,deadline=d,scope=label,method_a=a,method_b=b,n=len(panel),
                    both=outcomes.count((True,True)), a_only=outcomes.count((True,False)),
                    b_only=outcomes.count((False,True)),neither=outcomes.count((False,False))))
    return points,paired,stratified


def write_csv(name,table):
    with (ROOT/name).open("x",newline="") as file:
        writer=csv.DictWriter(file,fieldnames=list(table[0]));writer.writeheader();writer.writerows(table)


def main():
    import hashlib
    for filename in ("calibration.sha256","raw.sha256","design.sha256","inputs.sha256","source.sha256"):
        for line in (ROOT/filename).read_text().splitlines():
            digest,name=line.split(maxsplit=1)
            with (ROOT/name).open("rb") as file:
                assert hashlib.file_digest(file,"sha256").hexdigest()==digest,name
    records=rows("evaluation.jsonl")
    assert len(records)==CONFIG["evaluation_count"]
    assert len({r["id"] for r in records})==len(records)
    check=audit(records)
    points,paired,stratified=analyze(records)
    for file,table in (("coverage.csv",points),("paired.csv",paired),("families.csv",stratified)):
        write_csv(file,table)
    summary={"audit":check,"points":points,"primary":[r for r in points
             if (r["bytes"],r["deadline"])==(CONFIG["primary_budget"],CONFIG["primary_deadline"])]}
    with (ROOT/"summary.json").open("x") as file:
        json.dump(summary,file,indent=2)
        file.write("\n")
    print(json.dumps({"audit":check,"primary":summary["primary"]},indent=2))


if __name__=="__main__":
    main()

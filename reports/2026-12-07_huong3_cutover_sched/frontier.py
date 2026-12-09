"""Capacity and cohort admission over each old-work case."""
import csv
from collections import Counter
import json
from ablate import V04, jobs_and_capacity, fifo, subtract_old, quota, START, LAST, UNIT

def whole(on_time,n):
    return 20*(n-on_time)<=n

source=json.loads((V04/'native/pilot/manifest.json').read_text())
tbs={int(k):int(v) for k,v in csv.reader((V04/'oracle/tbs.csv').open())}
totals=[]
for row in source:
    if row['arm']!='stock' or row['rate']!=4:
        continue
    old,new,_,actual,_=jobs_and_capacity(V04/'native'/row['path'],row['sha256'])
    groups=[(r,d,n) for (r,d),n in sorted(Counter((r,d) for r,d,*_ in new).items())]
    out={}
    for b in range(2120,2401,4):
        c=dict.fromkeys(range(START+1,LAST+1),b)
        reserve,left=subtract_old(old,c)
        f=fifo(old+new,c)[0]['new']
        a=quota(groups,left)
        out[b]=(f,a,reserve)
    totals.append(dict(id=row['id'],old=len(old),actual=actual,
                       fifo24=out[tbs[24]][0],admit24=out[tbs[24]][1],
                       fifo25=out[tbs[25]][0],admit25=out[tbs[25]][1],
                       fifo_min=next((k for k,(f,a,old_required) in out.items() if whole(f,len(new)) and old_required==len(old)),None),
                       admit_min=next((k for k,(f,a,old_required) in out.items() if whole(a,len(new)) and old_required==len(old)),None)))
print(json.dumps(totals,indent=2))

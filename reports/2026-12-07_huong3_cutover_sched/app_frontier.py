"""Capacity headroom at the fixed application's 12-ms deadline."""
import csv
from pathlib import Path
from collections import Counter
import json
from ablate import START,LAST,MS,quota,subtract_old,fifo,jobs_and_capacity
from native.capture import sha

ROOT=Path(__file__).resolve().parent
rows=json.loads((ROOT/'native/dev/manifest.json').read_text())
out=[]
for r in rows:
    if r['arm']!='partial' or r['prefill']!=2:
        continue
    location=ROOT/'native'/r['path']
    old,_,_,_,_=jobs_and_capacity(location,r['sha256'])
    assert sha(location)==r['sha256']
    with location.open() as f:
        data=list(csv.DictReader(f))
    jobs=[]
    for entry in data:
        if entry['kind']!='tx':
            continue
        t,site,seq=map(int,(entry['t_ns'],entry['site'],entry['seq']))
        start=t//MS+site
        if START<=start<368:
            jobs.append((start+1,(t+9*MS)//MS,seq,530,'new'))
    groups=[(r,d,n) for (r,d),n in Counter((a,b) for a,b,*_ in jobs).items()]
    first={}
    for model in range(2196,2597,4):
        service=dict.fromkeys(range(START+1,LAST+1),model)
        met,remaining=subtract_old(old,service)
        if met!=len(old):
            continue
        ef=quota(groups,remaining)
        ef_fifo=fifo(old+jobs,service)[0]['new']
        if 'admit' not in first and 20*(len(jobs)-ef)<=len(jobs):
            first['admit']=model
        if 'fifo' not in first and 20*(len(jobs)-ef_fifo)<=len(jobs):
            first['fifo']=model
    out.append({'id':r['id'],'required':first})
print(json.dumps(out,indent=2))

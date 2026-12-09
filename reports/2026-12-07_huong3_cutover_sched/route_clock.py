"""Check headroom when retaining application releases and changing only cutover epoch."""
from collections import Counter
import csv
import json
from pathlib import Path
from ablate import START,LAST,MS,quota,subtract_old,jobs_and_capacity
from native.capture import sha

ROOT=Path(__file__).resolve().parent
records=json.loads((ROOT/'native/dev/manifest.json').read_text())
out=[]
for record in records:
    if record['arm']!='partial' or record['prefill']!=2:
        continue
    path=ROOT/'native'/record['path']
    old,_,_,_,_=jobs_and_capacity(path,record['sha256'])
    assert sha(path)==record['sha256']
    with path.open() as f:
        data=list(csv.DictReader(f))
    # 367 is not cohort under any tested cutover. Use held application releases.
    offered=[int(r['t_ns']) for r in data if r['kind']=='tx' and 320<=int(r['t_ns'])//MS<367]
    scenarios=[]
    for cap in (2240,2272,2292):
        peak=dict.fromkeys(range(321,LAST+1),cap)
        old_on_time,remaining=subtract_old(old,peak)
        for switch in range(328,357,2):
            count=Counter((t//MS+1+(t//MS>=switch),(t+9*MS)//MS) for t in offered)
            groups=[(r,d,n) for (r,d),n in sorted(count.items())]
            saved=quota(groups,remaining)
            scenarios.append(dict(cap=cap,switch=switch,min_late=len(offered)-saved,
                                  within_budget=20*(len(offered)-saved)<=len(offered) and old_on_time==len(old)))
    out.append(dict(id=record['id'],scenarios=scenarios))
print(json.dumps(out,indent=2))

"""Locate the first loan relative to the last planned burst release."""
from pathlib import Path
from statistics import median
import json
import sys

ROOT=Path(__file__).resolve().parent
ARMS=('expiry_g4','ack1000_g4_r16','ack4000_g4_r16','acklost_g4')


def score(panel):
    data=[json.loads(x) for x in (ROOT/panel/'scored.jsonl').open()]
    out={}
    for arm in ARMS:
        chosen=[x for x in data if x['arm']==arm and x['radio_open']]
        pairs=[]
        for row in chosen:
            plan={}
            for line in (ROOT/panel/row['path']).open():
                if line.startswith('plan,'):
                    _,_,i,_,_,size=line.rstrip().split(',')
                    plan[int(i)]=int(size)
                elif not line.startswith('kind,'):
                    break
            assert len(plan)==48
            end=max(k for k,v in plan.items() if v>row['rate'])
            pairs.append((row['first_loan'],end))
        first=[t for t,_ in pairs if t is not None]
        request=[row['request_bytes'] for row in chosen]
        out[arm]=dict(active=len(chosen),earlier_than_last_burst=sum(t is not None and t<end for t,end in pairs),
                      same_slot=sum(t is not None and t==end for t,end in pairs),
                      later_than_last_burst=sum(t is not None and t>end for t,end in pairs),
                      no_loan=sum(t is None for t,end in pairs),
                      first_min=min(first),first_median=median(first),first_max=max(first),
                      request_median=median(request),request_min=min(request),request_max=max(request))
    return out


if __name__=='__main__':
    print(json.dumps({p:score(p) for p in sys.argv[1:]},indent=2))

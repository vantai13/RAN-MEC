"""Independent receiver-time, applied-route, and policy-causality audit."""
import argparse
from collections import Counter
import csv
import hashlib
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent


def audit(folder):
    scheduled = json.loads((folder/'manifest.json').read_text())
    scored = {(r['id'],r['arm']):r for row in (folder/'scored.jsonl').open() for r in [json.loads(row)]}
    signatures = {}
    observations = 0
    activated = 0
    for e in scheduled:
        path = folder/e['path']
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest()==e['sha256']
        rows=list(csv.reader(data.decode().splitlines()))[1:]
        events=[(kind,*map(int,fields)) for kind,*fields in rows]
        release={seq:(t, site, kind) for kind,t,seq,site,_,_ in events if kind in ('tx','decline')}
        actual={seq:t for kind,t,seq,_,_,_ in events if kind=='reassemble'}
        switch=[(t,slot,action,wait) for kind,t,slot,action,_,wait in events if kind=='switch']
        assert len(switch)==1
        sw,slot,action,wait=switch[0]
        snap=[(t,backlog,act,n,service) for k,t,backlog,act,n,service in events if k=='observe']
        assert snap[-1][0]==sw and snap[-1][2]==action and all(v[2]==0 for v in snap[:-1])
        for t,backlog,act,n,service in snap:
            heard=t-e['control_delay']*1000
            tx=Counter()
            for kind,time,seq,site,_,amount in events:
                if time>=heard:
                    continue
                if kind=='ing':
                    tx[seq]+=amount
                elif kind=='piece':
                    tx[seq]-=amount
                elif kind=='drop':
                    tx[seq]=0
            if sum(tx.values())!=backlog:
                # A same-timestamp scheduler event can run before the observer.
                cc=Counter()
                for kind,time,seq,site,_,amount in events:
                    if time==heard and kind in ('ing','piece','drop'):
                        cc[seq]+=amount if kind=='ing' else (-amount if kind=='piece' else -tx[seq])
                assert sum(tx.values())+sum(cc.values())==backlog,(e,heard,backlog)
            observations+=1
        assert all((t>=sw)==bool(site) for t,site,_ in release.values())
        cohort={i:t for i,(t,_,_) in release.items() if 320000000<=t<368000000}
        late={i for i,(t,_,_) in release.items() if actual.get(i,float('inf'))>t+12000000}
        scored_row=scored[e['id'],e['arm']]
        assert len(cohort)==scored_row['offered']
        assert len(late & cohort.keys())==scored_row['late']
        assert len(late & cohort.keys())*20<=len(cohort) if scored_row['compliant'] else len(late & cohort.keys())*20>len(cohort)
        assert wait==scored_row['wait'] and (action==2)==scored_row['forced']
        assert [i for i in sorted(late) if release[i][0]<336000000]==scored_row['old_336']
        offered={i:v[0] for i,v in release.items()}
        assert signatures.setdefault(e['id'],offered)==offered
        activated+=any(kind=='gate' and seq==1 for kind,_,seq,_,_,_ in events)
    return dict(audited=len(scheduled),matched_cases=len(signatures),observations=observations,radio_activation=activated)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folders',nargs='+')
    args=p.parse_args()
    print(json.dumps({d:audit(ROOT/d) for d in args.folders},indent=2))

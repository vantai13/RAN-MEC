"""Predecision, eNB-only telemetry guards with fixed original SYS2 outcome definitions."""
from collections import Counter
import csv
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
from capture import ROOT, ORIGINAL, sha

sys.path.insert(0,str(ORIGINAL.parent/'frontier'))
from events import read_native
from evaluate import assess

MS=1_000_000
T0=320*MS


def extract(row):
    assert sha(ROOT/row['radio'])==row['radio_sha256']
    with (ROOT/row['radio']).open(newline='') as feed:
        items=[(r['kind'],int(r['t_ns']),int(r['forwarded']))
               for r in csv.DictReader(feed) if int(r['t_ns'])<T0]
    cqi=[(t,v) for k,t,v in items if k=='cqi']
    assert cqi
    out={'last':cqi[-1][1],'fresh_ms':-Fraction(T0-cqi[-1][0],MS)}
    for width in (20,40,80):
        recent=[v for t,v in cqi if t>=T0-width*MS]
        harq=[v for k,t,v in items if k=='harq' and t>=T0-width*MS]
        if recent:
            out[f'min{width}']=min(recent)
            out[f'mean{width}']=Fraction(sum(recent),len(recent))
        if len(harq)>=4:
            out[f'ack{width}']=Fraction(harq.count(0),len(harq))
    return out


def gate(rows,key,th):
    available=[r for r in rows if key in r['features'] and r['features'][key]>=th]
    return available


def count(rows,kept,k):
    decisions=[r['label'][k] for r in kept]
    return dict(issued=len(kept),invalid=sum(not d['valid'] for d in decisions),
                compliant=sum(r['label'][k]['compliant'] for r in rows),
                compliant_issued=sum(d['compliant'] for d in decisions),
                correct_valid=sum(d['valid'] and d['approve'] and d['compliant'] for d in decisions),
                false=sum(d['approve'] and not d['compliant'] for d in decisions))


def learn(rows,k):
    features=dict(last=range(16),fresh_ms=range(-40,1),
                  **{f'{key}{w}':range(16) for w,key in product((20,40,80),('min','mean'))},
                  **{f'ack{w}':[Fraction(i,20) for i in range(21)] for w in (20,40,80)})
    trials=[]
    for feature, thresholds in features.items():
        for threshold in thresholds:
            trials.append(({'feature':feature,'threshold':str(threshold)},gate(rows,feature,threshold)))
    for th in range(16):
        kept=gate(gate(rows,'min40',th),'ack40',1)
        trials.append(({'feature':'min40_and_ack40','threshold':str(th)},kept))
    screened=[{**rule,**count(rows,kept,k)} for rule,kept in trials]
    stable=[r for r in screened if r['issued']>=24 and 20*r['invalid']<=r['issued']]
    selected=max(stable,key=lambda r:r['issued'],default=None)
    if selected:
        selected['useful']=bool(4*selected['correct_valid']>=selected['compliant'] and
                                0<selected['compliant_issued']<selected['issued'])
    return {'trials':len(trials),'passes_validity_stage':len(stable),'chosen':selected,
            'min_invalid_fraction':min((Fraction(r['invalid'],r['issued'])
                                        for r in screened if r['issued']>=24),default=None),
            'presence':dict(Counter(k for r in rows for k in r['features']))}


if __name__=='__main__':
    subprocess.run(['sha256sum','-c','feedback.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=ROOT/'feedback_cal',check=True,stdout=sys.stderr)
    side={r['id']:r for r in json.loads((ROOT/'feedback_cal'/'manifest.json').read_text())}
    joined=[]
    for old in read_native(ORIGINAL,ORIGINAL/'cal/manifest.json',460):
        rep=side[old['id']]
        assert old['sha256']==rep['sha256'] and old['ns3_run']==rep['ns3_run']
        joined.append({'features':extract(rep),'label':{k:assess(old,12,(k,3)) for k in (2,3)}})
    assert len(joined)==240
    explain=Counter()
    for row in joined:
        for key in ('last','min40','ack40'):
            if key in row['features']:
                explain[f'{key}_all']+=1
                explain[f'{key}_saturated']+=row['features'][key]==(1 if key.startswith('ack') else 15)
    print(json.dumps({'feature_support':dict(explain),'contracts':{k:learn(joined,k) for k in (2,3)}},
                     indent=2,default=str))

"""Select one predecision risk policy on exposed data, then score fresh splits."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LOOP = ROOT.parent
SYS2 = LOOP.parent/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'frontier'))
from evaluate import fifo_bound, outcome
from events import read_native
from risk import binomial_interval, invert_tail

ALPHA = Fraction(1,20)
THRESHOLDS = (Fraction(0),Fraction(1,50),Fraction(1,20),Fraction(1,10))


def policies():
    return [dict(k=k,cutoff=deadline,limit=str(threshold))
            for k in (2,3) for deadline in (9,8,7,6,4) for threshold in THRESHOLDS]


def read(native,panel,n):
    manifest = native/panel/'manifest.json'
    expected = json.loads(manifest.read_text())
    rows = []
    for row in read_native(native,manifest,460):
        assert row['return_code'] == 0 and row['arrival_verified'] and not row['issues']
        compliant,miss,eligible = outcome(row,12)
        assert compliant is not None and eligible == sum(row['plan']) > 0
        rows.append(dict(id=row['id'],risk=not compliant,ns3_run=row['ns3_run'],
                         rate=row['rate'],distance=row['distance'],state=row['q_tx'],
                         plan=row['plan'],eligible=eligible,actual_misses=miss))
    assert len(rows) == len(expected) == len({r['ns3_run'] for r in rows}) == n
    return rows


def issue(row,policy):
    if 'rate_max' in policy:
        return row['rate'] <= policy['rate_max']
    n0 = fifo_bound(row['plan'],[policy['k']]*68,row['state'],policy['cutoff'])
    return Fraction(n0,row['eligible']) <= Fraction(policy['limit'])


def report(rows,policy):
    approved = [r for r in rows if issue(r,policy)]
    n, approved_safe, missed = len(rows),sum(not r['risk'] for r in approved),sum(r['risk'] for r in approved)
    compliant = sum(not r['risk'] for r in rows)
    approvals = len(approved)
    safe_lb = invert_tail(approved_safe,compliant,float(ALPHA)) if approved_safe else 0
    risk_ub = 1-invert_tail(approvals-missed,approvals,float(ALPHA)) if approvals>missed else 1
    return dict(episodes=n,compliant=compliant,noncompliant=n-compliant,issued=approvals,
                correct=approved_safe,false=missed,
                coverage_ci95=binomial_interval(approved_safe,compliant),
                conditional_risk_ci95=binomial_interval(missed,approvals),
                joint_risk_ci95=binomial_interval(missed,n),
                coverage_lb95=safe_lb,conditional_risk_ub95=risk_ub,
                ci_gate=bool(approvals>=59 and compliant and n>compliant and risk_ub<=.05 and safe_lb>=.25))


def choose(rows):
    trials = [{'policy':p,'development':report(rows,p)} for p in policies()]
    candidates = [r for r in trials if r['development']['issued']>=59 and
                  r['development']['conditional_risk_ub95']<=.05]
    selected = max(candidates,key=lambda r:(r['development']['correct'],-r['development']['false']),
                   default=None)
    return selected,trials


def comparisons(rows,p):
    configs = {'selected':p,'direct_rate1':{'rate_max':1},
               'sys1':{'k':2,'cutoff':9,'limit':'1/20'},'static33':{'k':3,'cutoff':9,'limit':'1/20'}}
    return {**{key:report(rows,policy) for key,policy in configs.items()},
            'paired': {
                key: {'new_only_correct':sum(not r['risk'] and issue(r,p) and not issue(r,ref) for r in rows),
                      'ref_only_correct':sum(not r['risk'] and issue(r,ref) and not issue(r,p) for r in rows),
                      'new_only_false':sum(r['risk'] and issue(r,p) and not issue(r,ref) for r in rows),
                      'ref_only_false':sum(r['risk'] and issue(r,ref) and not issue(r,p) for r in rows)}
                for key,ref in configs.items() if key!='selected'
            },
            'selected_by_distance': {str(d):report([r for r in rows if r['distance']==d],p)
                                     for d in sorted({r['distance'] for r in rows})}}


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=('develop','cal2','truth2','shift2'))
    args = parser.parse_args()
    subprocess.run(['sha256sum','-c','risk/source.sha256'],cwd=LOOP,check=True,stdout=sys.stderr)
    if args.stage=='develop':
        rows=read(SYS2/'native','cal',240)
        nominee,trials=choose(rows)
        output={'selected':nominee,'trials':trials}
        if nominee:
            output['exposed_nominal']=comparisons(read(SYS2/'native','heldout',240),nominee['policy'])
    else:
        lock = 'risk/nominee.sha256' if args.stage=='cal2' else 'truth.sha256'
        subprocess.run(['sha256sum','-c',lock],cwd=LOOP,check=True,stdout=sys.stderr)
        selected=json.loads((ROOT/'development.json').read_text())['selected']
        assert selected is not None
        subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=LOOP/'native'/args.stage,check=True,stdout=sys.stderr)
        rows=read(LOOP/'native',args.stage,120 if args.stage=='shift2' else 240)
        output={'policy':selected['policy'],'metrics':comparisons(rows,selected['policy'])}
    print(json.dumps(output,indent=2))

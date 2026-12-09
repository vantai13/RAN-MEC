"""Matched application/competitor deadline outcomes and oracle opportunity."""
from collections import Counter, defaultdict
import argparse
import csv
import json
from pathlib import Path

from compare import ROOT, load, compare


def events(path):
    offered, delivered = {}, {}
    target_releases,target_delivered={},{}
    resources=Counter()
    for r in csv.DictReader(path.open()):
        kind=r['kind']
        t,seq=int(r['t_ns']),int(r['seq'])
        if kind=='bg_tx' and 320000000<=t<388000000:
            offered[seq]=t
        elif kind=='bg_rx':
            delivered[seq]=t
        elif kind in ('tx','decline') and 320000000<=t<368000000:
            target_releases[seq]=t
        elif kind=='reassemble':
            target_delivered[seq]=t
        elif kind in ('prb_new','prb_retx') and 324000000<=t<368000000:
            resources[int(r['site'])]+=int(r['bytes'])
    bg={i:t for i,t in offered.items() if delivered.get(i,float('inf'))-t<=12000000}
    target={i:t for i,t in target_releases.items() if target_delivered.get(i,float('inf'))-t<=12000000}
    margin=sorted((t+12000000-target_delivered[i])/1000000 for i,t in target_releases.items()
                  if i in target_delivered)
    return bg, target, margin, resources


def summary(name):
    rows=load(name)
    reference=rows['radio3_now']
    bgs={}
    targets={}
    margins={}
    prbs={}
    for a, trial in rows.items():
        for i,entry in trial.items():
            bgs[a,i],targets[a,i],margins[a,i],prbs[a,i]=events(ROOT/name/entry['path'])
    outcomes=compare(rows)
    oracle=dict(any_compliant=0,joint_packet_preservation=0,eligible=0,
                gains_any=0,gains_joint=0)
    slices=defaultdict(Counter)
    for i,r in reference.items():
        oracle['eligible']+=r['radio_open']
        any_ok=False
        joint_ok=False
        for a,trials in rows.items():
            if a=='stock':
                continue
            u=trials[i]
            all_bg_ok=set(bgs['radio3_now',i]) <= bgs[a,i].keys()
            old_ok=set(u['old_336']) <= set(r['old_336'])
            any_ok|=u['compliant']
            joint_ok|=u['compliant'] and all_bg_ok and old_ok
        oracle['any_compliant']+=any_ok
        oracle['joint_packet_preservation']+=joint_ok
        oracle['gains_any']+=any_ok and not r['compliant']
        oracle['gains_joint']+=joint_ok and not r['compliant']
    for a,trials in rows.items():
        stats=Counter()
        hist=Counter()
        for i,r in trials.items():
            bp,tp=bgs['radio3_now',i],targets['radio3_now',i]
            harms=set(bp)-bgs[a,i].keys()
            gains=set(bgs[a,i])-bp.keys()
            stats['bg_reversed']+=len(harms)
            stats['bg_recovered']+=len(gains)
            stats['target_reversed']+=len(set(tp)-targets[a,i].keys())
            stats['target_recovered']+=len(set(targets[a,i])-tp.keys())
            stats['bg_pairs_harmed']+=bool(harms)
            stats['old336_bg_clean_compliant']+=r['compliant'] and not harms and set(r['old_336'])<=set(reference[i]['old_336'])
            stats['commanded_loan_slot_groups']+=len(r['loan_slots'])*(int(a.split('_g')[1][0]) if '_g' in a else 0)
            stats['competing_prb_delta']+=prbs[a,i][1]-prbs['radio3_now',i][1]
            stats['protected_prb_delta']+=prbs[a,i][0]-prbs['radio3_now',i][0]
            hist.update(margins[a,i])
            k=f"{r['rate']}/{r['prefill']}"
            slices[a][k]+=r['compliant']
        outcomes[a]['packet']=dict(stats)
        total=sum(hist.values())
        goals=[int(total*q) for q in (.05,.5,.95)]
        rank=0
        quant=[]
        for x,count in sorted(hist.items()):
            rank+=count
            while goals and rank>goals[0]:
                goals.pop(0)
                quant.append(x)
        outcomes[a]['deadline_margin_p05_p50_p95_ms_delivered']=quant
    return dict(oracles=oracle,overall=outcomes,compliant_slices=slices)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder')
    args=parser.parse_args()
    print(json.dumps(summary(args.folder),indent=2))

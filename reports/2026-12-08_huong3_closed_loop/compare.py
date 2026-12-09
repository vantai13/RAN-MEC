"""Descriptive paired route-policy comparison and action headroom."""
from collections import defaultdict
from math import comb
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    rows=defaultdict(dict)
    for line in (ROOT/name/'scored.jsonl').open():
        r=json.loads(line)
        assert r['id'] not in rows[r['arm']]
        rows[r['arm']][r['id']]=r
    return rows


def compare(rows):
    out={}
    for a, trials in rows.items():
        s=list(trials.values())
        clean={
            'n':len(s),'compliant':sum(r['compliant'] for r in s),
            'offered':sum(r['offered'] for r in s),'late':sum(r['late'] for r in s),
            'wait_mean_ms':sum(r['wait'] for r in s)/len(s),
            'forced':sum(r['forced'] for r in s),
            'bg_rx':sum(r['bg_rx'] for r in s),'bg_late':sum(r['bg_late'] for r in s),
        }
        paired={}
        for b, ref in rows.items():
            if a==b:
                continue
            assert ref.keys()==trials.keys()
            wins=losses=old320=old336=0
            for i,r in trials.items():
                other=ref[i]
                assert r['offered_signature']==other['offered_signature']
                if a.startswith('radio3_') and b.startswith('radio3_') and r['control_delay']==other['control_delay']:
                    assert r['pre_signature']==other['pre_signature']
                    assert r['decline_signature']==other['decline_signature']
                wins+=r['compliant'] and not other['compliant']
                losses+=other['compliant'] and not r['compliant']
                old320+=len(set(r['old_320'])-set(other['old_320']))
                old336+=len(set(r['old_336'])-set(other['old_336']))
            p=sum(comb(wins+losses,k) for k in range(wins,wins+losses+1))/2**(wins+losses)
            paired[b]=dict(gained=wins,lost=losses,comp_delta=(wins-losses)/len(s),p_one_sided=p,
                           old_320_reversal=old320,old_336_reversal=old336)
        out[a]={**clean,'pairs':paired}
    return out


def headroom(rows):
    reference=rows['radio3_now']
    fixed={a:s for a,s in rows.items() if a=='radio3_now' or a.startswith('radio3_fixed')}
    if len(fixed)<2:
        return {}
    wins, no_change, trade = 0,0,0
    earliest=[]
    by_regime=defaultdict(lambda:[0,0,0])
    for i,r in reference.items():
        base=r['compliant']
        compliant_waits=[s[i]['wait'] for s in fixed.values() if s[i]['compliant']]
        k=f"{r['rate']}/{r['prefill']}"
        by_regime[k][0]+=1
        by_regime[k][1]+=base
        by_regime[k][2]+=bool(compliant_waits)
        if compliant_waits:
            earliest.append(min(compliant_waits))
        wins+=bool(compliant_waits) and not base
        no_change+=all(s[i]['compliant']==base for s in fixed.values())
        trade+=base and any(not s[i]['compliant'] for s in fixed.values())
    return dict(opportunity_gains=wins, earliest_wait_ms=earliest, constant_decisions=no_change,
                stock_switch_compliance_lost_under_at_least_one_action=trade, by_rate_prefill=by_regime)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('folder')
    a=p.parse_args()
    rows=load(a.folder)
    print(json.dumps(dict(overall=compare(rows),headroom=headroom(rows)),indent=2))

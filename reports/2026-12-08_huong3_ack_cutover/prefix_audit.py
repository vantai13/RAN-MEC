"""Check invariant of common data-path events before lending starts, plus ACK fallback."""
from pathlib import Path
import csv
import json
import sys

import boost_study
from study import ARMS, ROOT


def read(p):
    return [(r['kind'],int(r['t_ns']),int(r['seq']),int(r['site']),int(r['rnti']),int(r['bytes']))
            for r in csv.DictReader(p.open())]


def payload(trace, before):
    control={'request','retired','retired_rx','loan'}
    return [r for r in trace if r[1]<before and r[0] not in control]


def audit(panel):
    f=ROOT/panel
    d=json.loads((f/'manifest.json').read_text())
    references={}
    variants=[]
    for row in d:
        rows=read(f/row['path'])
        if row['arm']=='radio3_now':
            references[row['id']]=rows
        elif ARMS[row['arm']][3]:
            start=next((r[1] for r in rows if r[0]=='loan' and r[3]==1),460_000_000)
            variants.append((row,start,rows))
    checks=0
    fallback=0
    fallback_before_global=0
    for row,start,trace in variants:
        base=references[row['id']]
        a,b=payload(trace,start),payload(base,start)
        assert a==b,(panel,row['arm'],row['id'])
        if ARMS[row['arm']][5]:
            assert not any(r[0]=='retired_rx' for r in trace)
            fixed_arm = 'expiry_g4' if ARMS[row['arm']][1]==4 else 'fixed348'
            fixed_row=next(m for m in d if m['id']==row['id'] and m['arm']==fixed_arm)
            if start>=347_999_990:
                assert payload(trace,460_000_001)==payload(read(f/fixed_row['path']),460_000_001),(panel,row)
                fallback+=1
            else:
                fallback_before_global+=1
        checks+=1
    return dict(exact_preloan_trace_matches=checks,exact_loss_fallback_matches=fallback, local_expiry_before_fixed=fallback_before_global)


if __name__=='__main__':
    print(json.dumps({p:audit(p) for p in sys.argv[1:]},indent=2))

"""Screen adaptive link controls on development; independently confirm a frozen nomination."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
SYS2=ROOT.parents[1]/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'frontier'))
from events import read_native
from evaluate import assess,interval
from capture import CFG,sha

MS=1_000_000
BEGIN=320*MS
END=388*MS


def raw_rows(split):
    folder=ROOT/split
    subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=folder,check=True,stdout=sys.stderr)
    rows=json.loads((folder/'manifest.json').read_text())
    canonical=[r|{'rlc_sdu_bytes':530,'native_opportunities':list(range(321,389)),
                  'plan_eligible':[320,368]} for r in rows]
    output=folder/'for_sys2_reader.json'
    if not output.exists():
        with output.open('x') as f:
            json.dump(canonical,f)
    assert canonical==json.loads(output.read_text())
    for row in read_native(ROOT,output,460):
        assert row['arrival_verified'] and not row['issues']
        yield row


def sample(row):
    d=Counter()
    found=ROOT/row['radio']
    assert sha(found)==row['radio_sha256']
    with found.open(newline='') as f:
        for ev in csv.DictReader(f):
            if BEGIN<=int(ev['t_ns'])<END:
                if ev['kind']=='cqi':
                    value,used=(int(ev[x]) for x in ('value','forwarded'))
                    assert used<=value
                    d['suppressed']+=used<value
                    d['cqi']+=1
                elif ev['kind']=='harq':
                    d['nack']+=ev['forwarded']=='1'
    with (ROOT/row['path']).open(newline='') as f:
        for ev in csv.DictReader(f):
            if BEGIN<=int(ev['t_ns'])<END and ev['kind'] in ('rx','bg_rx'):
                d[ev['kind']]+=int(ev['bytes'])
    return dict(d)


def collect(rows, stock, cap_rate_max):
    rows=sorted(rows,key=lambda x:x['id'])
    stock=sorted(stock,key=lambda x:x['id'])
    assert [(x['id'],x['ns3_run'],x['rate']) for x in rows]==[(x['id'],x['ns3_run'],x['rate']) for x in stock]
    issued=[x for x in rows if cap_rate_max==0 or x['rate']<=cap_rate_max]
    d=[x['label3'] for x in issued]
    n=len(rows)
    compliant=sum(x['label3']['compliant'] for x in rows)
    reference=sum(x['label3']['compliant'] for x in stock)
    support=len(issued)
    invalid=sum(not t['valid'] for t in d)
    correct=sum(t['compliant'] and t['valid'] and t['approve'] for t in d)
    false=sum(not t['compliant'] and t['approve'] for t in d)
    faulty=sum(t['theorem_violation'] for t in d)
    issued_compliant=sum(t['compliant'] for t in d)
    data=dict(episodes=n,issued=support,issued_compliant=issued_compliant,
              compliant=compliant,stock_compliant=reference,
              invalid_contract=invalid,correct_valid=correct,false_approval=false,
              theorem_violation=faulty,
              nack=sum(x['feedback'].get('nack',0) for x in rows),
              cqi_capped=sum(x['feedback'].get('suppressed',0) for x in rows),
              floor_bad_slots=sum(x['label3']['floor']['short'] for x in rows),
              tail_bad_sdu=sum(x['label3']['tail'].get('late',0)+x['label3']['tail'].get('missing_after_due',0)
                               for x in rows),
              goodput_mbps=sum(x['feedback'].get('rx',0)*8 for x in rows)/(n*68000),
              bg_goodput_mbps=sum(x['feedback'].get('bg_rx',0)*8 for x in rows)/(n*68000),
              stock_lost=sum(b['label3']['compliant'] and not a['label3']['compliant']
                             for a,b in zip(rows,stock,strict=True)),
              stock_gained=sum(a['label3']['compliant'] and not b['label3']['compliant']
                               for a,b in zip(rows,stock,strict=True)),
              invalid_ci95=interval(invalid,support) if support else None,
              coverage_ci95=interval(correct,compliant) if compliant else None)
    data['gate']=bool(support>=(24 if cap_rate_max==0 else 12) and 0<compliant<n and
                      20*invalid<=support and 4*correct>=compliant and faulty==0 and
                      10*(compliant-reference)>=-n)
    return data


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('panel',choices=['explore','truth','shift'])
    args=cli.parse_args()
    subprocess.run(['sha256sum','-c','source.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    if args.panel!='explore':
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    records=[]
    for row in raw_rows(args.panel):
        records.append({**{k:row[k] for k in ('id','arm','ns3_run','distance','rate','prefill','background','q_tx','q_if')},
                        'label3':assess(row,12,(3,3)),'label2':assess(row,12,(2,3)),'feedback':sample(row)})
    by_arm={key:[r for r in records if r['arm']==key] for key in CFG['arms']}
    policy_scopes=(0,1) if args.panel=='explore' else (json.loads((ROOT/'selected.json').read_text())['max_rate'],)
    plans=[]
    for arm,rows in by_arm.items():
        if rows:
            plans.extend({'arm':arm,'max_rate':max_rate,**collect(rows,by_arm['stock'],max_rate)}
                         for max_rate in policy_scopes)
    eligible=[x for x in plans if x['arm']!='stock' and x['gate'] and x['cqi_capped']>0]
    prefer=lambda d:(Fraction(d['correct_valid'],d['compliant']),-d['invalid_contract'],
                     d['max_rate']==0,d['goodput_mbps'])
    selected=max(eligible,key=prefer,default=None) if args.panel=='explore' else None
    with (ROOT/args.panel/'case_results.jsonl').open('x') as f:
        for record in records:
            f.write(json.dumps(record,separators=(',',':'))+'\n')
    print(json.dumps({'chosen':selected,'policies':plans},indent=2))

"""Paired cutover score counting all offered packets and immutable release clocks."""
from collections import Counter
import argparse,csv,json,subprocess
from pathlib import Path
from capture import ROOT,sha

NS=1_000_000
D=12*NS


def grade(record):
    p=ROOT/record['path']
    assert sha(p)==record['sha256']
    plan={}
    offered={}
    background={}
    arrivals={}
    completion={}
    received_bg={}
    pending={}
    declines=set()
    decision=None
    prbs=Counter()
    tbs=0
    with p.open(newline='') as f:
        for event in csv.DictReader(f):
            kind=event['kind']
            t,seq,site,amount=map(int,(event['t_ns'],event['seq'],event['site'],event['bytes']))
            if kind=='plan':
                plan[seq]=amount
            elif kind in ('tx','decline'):
                assert seq not in offered
                bucket=t//NS+site
                offered[seq]=(t,bucket)
                if kind=='decline':
                    assert bucket==amount
                    declines.add(seq)
            elif kind=='bg_tx':
                background[seq]=t
            elif kind=='bg_rx':
                received_bg[seq]=t
            elif kind=='ing':
                arrivals[seq]=t
                if t<320*NS:
                    pending[seq]=amount
            elif kind=='piece' and t<=320*NS:
                pending[seq]-=amount
                assert pending[seq]>=0
                if pending[seq]==0:
                    del pending[seq]
            elif kind=='reassemble':
                assert seq not in completion
                completion[seq]=t
            elif kind=='decision':
                assert t==320*NS+100
                decision=(seq,amount)
                assert decision==(len(pending),sum(pending.values()))
            elif kind in ('prb_new','prb_retx') and 320*NS<t<=388*NS:
                prbs[site,kind]+=amount
                if site==0:
                    assert 0<amount<=(24 if record['arm'] in ('stock','prefix24') else 25)
            elif kind=='dci_new' and site==0 and 320*NS<t<=388*NS:
                tbs=max(tbs,amount)
    assert not declines&arrivals.keys()
    assert all(seq in arrivals and arrivals[seq]//NS==bucket
        for seq,(_,bucket) in offered.items() if 320<=bucket<368 and seq not in declines)
    cohort={seq:t for seq,(t,bucket) in offered.items() if 320<=bucket<368}
    measured=Counter(b for _,b in offered.values() if 320<=b<368)
    assert all(plan.get(t,0)==measured[t] for t in range(320,368))
    assert len(declines)<=len(cohort)//20
    late_app=[seq for seq,t in cohort.items() if completion.get(seq,float('inf'))>t+D]
    late_rlc=[seq for seq in cohort if completion.get(seq,float('inf'))>arrivals.get(seq,cohort[seq])+D]
    old={seq:t for seq,(t,bucket) in offered.items() if t<320*NS}
    old_late=[seq for seq,t in old.items() if completion.get(seq,float('inf'))>t+D]
    old_delays=[completion[seq]-t for seq,t in old.items() if seq in completion]
    first_bg={id:t for id,t in background.items() if 320*NS<=t<388*NS}
    bg_late=sum(received_bg.get(id,float('inf'))>t+D for id,t in first_bg.items())
    return {**record,'offered':len(cohort),'declined':len(declines),'declined_ids':sorted(declines),
            'late_app':len(late_app),'late_rlc':len(late_rlc),'old_offered':len(old),'old_late':old_late,
            'max_old_delay_ns':max(old_delays,default=0),'old_at_decision_bytes':sum(pending.values()),
            'compliant':20*len(late_app)<=len(cohort),'compliant_rlc':20*len(late_rlc)<=len(cohort),
            'bg_rx':sum(320*NS<=v<388*NS for v in received_bg.values()),'bg_late':bg_late,
            'protected_prb':sum(n for (site,kind),n in prbs.items() if site==0),'max_tbs':tbs,
            'release_clock':json.dumps(offered,separators=(',',':'))}


def aggregate(rows):
    reference={r['id']:r for r in rows if r['arm']=='stock'}
    payload={}
    for arm in sorted({r['arm'] for r in rows}):
        arm_rows=[r for r in rows if r['arm']==arm]
        assert {r['id'] for r in arm_rows}==reference.keys()
        for row in arm_rows:
            assert reference[row['id']]['release_clock']==row['release_clock'],row['id']
        gained=sum(r['compliant'] and not reference[r['id']]['compliant'] for r in arm_rows)
        lost=sum(not r['compliant'] and reference[r['id']]['compliant'] for r in arm_rows)
        payload[arm]=dict(n=len(arm_rows),compliant=sum(r['compliant'] for r in arm_rows),
            compliant_rlc=sum(r['compliant_rlc'] for r in arm_rows),gains=gained,losses=lost,
            old_new_late=sum(len(set(r['old_late'])-set(reference[r['id']]['old_late'])) for r in arm_rows),
            old_recovered=sum(len(set(reference[r['id']]['old_late'])-set(r['old_late'])) for r in arm_rows),
            old_worst_paired_delay_change_ns=max(r['max_old_delay_ns']-reference[r['id']]['max_old_delay_ns'] for r in arm_rows),
            bg_rx=sum(r['bg_rx'] for r in arm_rows),bg_late=sum(r['bg_late'] for r in arm_rows),
            declines=sum(r['declined'] for r in arm_rows),native_late=sum(r['late_app'] for r in arm_rows),
            max_tbs=max(r['max_tbs'] for r in arm_rows),prb_avg=sum(r['protected_prb'] for r in arm_rows)/(len(arm_rows)*68))
    return payload


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('split',choices=('dev','truth'))
    a=cli.parse_args()
    subprocess.run(['sha256sum','-c','lock.sha256'],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
    if a.split=='truth':
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
    folder=ROOT/a.split
    subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=folder,check=True,stdout=subprocess.DEVNULL)
    rows=[grade(r) for r in json.loads((folder/'manifest.json').read_text())]
    split_results={'all':aggregate(rows)}
    for p in sorted({r['prefill'] for r in rows}):
        split_results[f'prefill{p}']=aggregate([r for r in rows if r['prefill']==p])
    with (folder/'scored.jsonl').open('x') as f:
        for row in rows:
            f.write(json.dumps({k:v for k,v in row.items() if k!='release_clock'},separators=(',',':'))+'\n')
    print(json.dumps(split_results,indent=2))

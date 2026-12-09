"""Native matched comparisons of receiver-retirement feedback at replica switch."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'2026-12-08_huong3_closed_loop'))
import experiment
import loan_study
import compare, loan_compare
from audit import audit as reference_audit

compare.ROOT=ROOT
loan_compare.ROOT=ROOT
# mode, groups, start, retirement, round-trip microseconds, drop, rival margin.
ARMS={'radio3_now':('none',0,336,0,1000,0,16)}
for t in (332,336,340,344,348):
    ARMS[f'fixed{t}']=('queue',3,t,0,1000,0,16)
for d,r,mode in product((0,500,1000,2000,4000),(16,546),('queue','fixed')):
    ARMS[f'ack{d}_r{r}_{mode}']=(mode,3,336,1,d,0,r)
ARMS['acklost']=('queue',3,336,1,1000,1,16)
ARMS['ack1000_r1076_queue']=('queue',3,336,1,1000,0,1076)
for arm,(mode,groups,start,*_) in ARMS.items():
    loan_study.LOANS[arm]=(mode,groups,44,2120,start)
    experiment.ARMS[arm]=experiment.ARMS['radio3_now']


def capture(row,arm,folder):
    mode,groups,start,retire,rtt,drop,reserve=ARMS[arm]
    return experiment.capture(row,arm,folder,0,binary_dir=ROOT/'native',
                              extra=dict(loanMode=mode,loanGroups=groups,loanBudget=44,
                                         loanThreshold=2120,loanFixedStart=start,loanCap=0,
                                         loanFit=1,retireGate=retire,roundTripUs=rtt,
                                         loseRetirement=drop,sourceReserve=reserve))


def audit_one(path,row):
    e=list(csv.DictReader(path.open()))
    release={int(r['seq']):int(r['t_ns']) for r in e if r['kind']=='tx' and int(r['t_ns'])<336000000}
    arrived={int(r['seq']):int(r['t_ns']) for r in e if r['kind']=='reassemble'}
    ack=[int(r['t_ns']) for r in e if r['kind']=='retired_rx']
    send=[int(r['t_ns']) for r in e if r['kind']=='retired']
    requested=[int(r['bytes']) for r in e if r['kind']=='request']
    after=[int(r['seq']) for r in e if r['kind']=='loan' and r['site']=='1']
    mode,groups,start,retire,rtt,drop,reserve=ARMS[row['arm']]
    last=max(release.values())+12000000
    if retire:
        assert len(send)==1 and len(requested)==1 and len(ack)==1-drop
        assert requested[0]==16+8*sum(t+12000000>336000101 for t in release.values())
        assert send[0]>=336000101+(rtt//2)*1000
        assert all(t+12000000<send[0] or arrived.get(seq,float('inf'))<=send[0]
                   for seq,t in release.items())
        if ack:
            assert ack[0]==send[0]+(rtt-rtt//2)*1000
        if after:
            act=after[0]*1000000-10
            assert act>last or (ack and ack[0]<=act)
            # Every old deadline is settled when the first loan is allowed.
            assert all(t+12000000<act or arrived.get(seq,float('inf'))<=act
                       for seq,t in release.items())
    elif after:
        assert after[0]>=start
    return {"request_bytes":sum(requested),"reply_bytes":16*len(send),
            "reported_at":ack[0] if ack else None,"first_loan":after[0] if after else None,
            "last_old_deadline_ns":last}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('capture','score','audit'))
    p.add_argument('panel')
    p.add_argument('--channel',choices=tuple(experiment.FADING),default='EPA')
    p.add_argument('--first',type=int,default=891000)
    p.add_argument('--repeat',type=int,default=1)
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--arms',nargs='+',choices=tuple(ARMS),default=list(ARMS))
    p.add_argument('--lock',type=Path)
    a=p.parse_args()
    folder=ROOT/a.panel
    if a.lock:
        subprocess.run(['sha256sum','-c',str(a.lock)],cwd=ROOT,check=True)
    receipt=folder/'manifest.json'
    if a.action=='capture':
        folder.mkdir()
        jobs=list(product(experiment.cases(a.first,a.repeat,a.channel),a.arms))
        start=perf_counter()
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            results=list(pool.map(lambda v:capture(*v,folder),jobs))
        receipt.write_text(json.dumps(results,indent=2)+'\n')
        (folder/'manifest.sha256').write_text(f'{experiment.sha(receipt)}  manifest.json\n')
        print(f'{len(results)} arm-episodes in {perf_counter()-start:.2f}s')
    elif a.action=='score':
        subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=folder,check=True)
        manifest=json.loads(receipt.read_text())
        with (folder/'scored.jsonl').open('x') as f:
            for row in manifest:
                path=folder/row['path']
                data=loan_study.score(row,path)
                data.update(audit_one(path,row))
                f.write(json.dumps(data,separators=(',',':'))+'\n')
    else:
        print(json.dumps(reference_audit(folder),indent=2))


if __name__=='__main__':
    main()

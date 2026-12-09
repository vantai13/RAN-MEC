"""Paired development and fixed fresh panels with the same 50-PRB resource budget."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
import argparse
import csv
import json
from pathlib import Path
import subprocess
from time import perf_counter

import experiment

ROOT=experiment.ROOT
LOANS={'stock':('none',0,0,0,334),'radio3_now':('none',0,0,0,334)}
for mode, groups, budget in product(('fixed','plan','queue','joint'),(1,2),(8,16)):
    LOANS[f'{mode}_g{groups}_b{budget}']=(mode,groups,budget,2120,334)
for groups in (1,2):
    LOANS[f'long_g{groups}']=('fixed',groups,36,2120,332)
# A fixed 332-ms intervention tests whether opportunity loss before the burst matters.
for groups, budget in product((1,2),(8,16)):
    LOANS[f'early_g{groups}_b{budget}']=('fixed',groups,budget,2120,332)
for mode in ('fixed','plan','queue','joint'):
    for groups in (1,2):
        source=f'{mode}_g{groups}_b16'
        LOANS[f'{source}_cap']=LOANS[source]
for arm in LOANS:
    if arm not in experiment.ARMS:
        experiment.ARMS[arm]=experiment.ARMS['radio3_now']


def capture(row, arm, folder, control_delay):
    mode, groups, budget, threshold, start=LOANS[arm]
    return experiment.capture(row,arm,folder,control_delay,binary_dir=ROOT/'loan',
                              extra=dict(loanMode=mode,loanGroups=groups,loanBudget=budget,
                                         loanThreshold=threshold,loanFixedStart=start,loanCap=arm.endswith("_cap")))


def score(row, path):
    result=experiment.score_trace(row,path)
    used=[]
    radio=0
    prbs={0:0,1:0}
    for e in csv.DictReader(path.open()):
        kind=e['kind']
        t,slot,applied,left,amount=(int(e[k]) for k in ('t_ns','seq','site','rnti','bytes'))
        if kind=='loan' and applied:
            used.append(slot)
        elif kind=='gate' and slot==1:
            radio=1
        elif kind in ('prb_new','prb_retx') and 332_000_000<=t<368_000_000:
            prbs[applied]+=amount
    assert len(used)<=LOANS[row['arm']][2]
    assert all(LOANS[row['arm']][4]<=t<368 for t in used)
    return dict(result,loan_slots=used,radio_open=radio,prbs=prbs)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('capture','score'))
    p.add_argument('folder')
    p.add_argument('--first',type=int,default=820000)
    p.add_argument('--repeat',type=int,default=1)
    p.add_argument('--channel',choices=tuple(experiment.FADING),default='EPA')
    p.add_argument('--arms',nargs='+',choices=tuple(LOANS),default=list(LOANS))
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--control-delay',type=int,default=0)
    p.add_argument('--lock',type=Path)
    a=p.parse_args()
    folder=ROOT/a.folder
    if a.lock:
        subprocess.run(['sha256sum','-c',str(a.lock)],cwd=ROOT,check=True)
    if a.action=='capture':
        folder.mkdir()
        jobs=[(r,k) for r in experiment.cases(a.first,a.repeat,a.channel) for k in a.arms]
        tick=perf_counter()
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            manifest=list(pool.map(lambda rk:capture(*rk,folder,a.control_delay),jobs))
        path=folder/'manifest.json'
        path.write_text(json.dumps(manifest,indent=2)+'\n')
        (folder/'manifest.sha256').write_text(f'{experiment.sha(path)}  manifest.json\n')
        print(f'{len(manifest)} episodes in {perf_counter()-tick:.2f}s')
    else:
        subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=folder,check=True)
        manifest=json.loads((folder/'manifest.json').read_text())
        with (folder/'scored.jsonl').open('x') as f:
            for row in manifest:
                f.write(json.dumps(score(row,folder/row['path']),separators=(',',':'))+'\n')


if __name__=='__main__':
    main()

"""Paired model intervention that bypasses simulated decoder errors."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from time import perf_counter

ROOT=Path(__file__).resolve().parent
PILOT=ROOT.parent/'native'/'pilot'
SYS2=ROOT.parents[1]/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'frontier'))
from events import read_native
from evaluate import assess

TRACE=Path('/home/vantai/research/simulators/ns-3-dev/src/lte/model/fading-traces')/'fading_trace_EPA_3kmph.fad'


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def execute(task):
    row,mode=task
    settings={k:row[k] for k in ('distance','rate','background','prefill')}
    settings.update(run=row['ns3_run'],rngSeed=row['ns3_seed'],phyErrors=int(mode=='data_bypass'),
                    bypassData=1,harq=1,shared=0,bandwidth=25,scheduler='rr',fading=TRACE)
    src=ROOT/row['out']
    with src.open('xb') as f,src.with_suffix('.stderr').open('xb') as err:
        subprocess.run([str(ROOT/'native'),*[f'--{k}={value}' for k,value in settings.items()]],
                       stdout=f,stderr=err,check=True,timeout=60)
    with src.open(newline='') as f:
        n=sum(1 for _ in csv.DictReader(f))
    return dict(id=row['id'],rate=row['rate'],distance=row['distance'],arm=mode,ns3_run=row['ns3_run'],
                return_code=0,rows=n,sha256=sha(src),path=str(src.relative_to(ROOT)),stop_ms=460,
                rlc_sdu_bytes=530,native_opportunities=list(range(321,389)),plan_eligible=[320,368])


if __name__=='__main__':
    subprocess.run(['sha256sum','-c','genie.sha256'],cwd=ROOT,check=True)
    stock=json.loads((PILOT/'manifest.json').read_text())
    stock=[r for r in stock if r['arm']=='stock' and r['rate']>1]
    out=ROOT/'genie'
    out.mkdir()
    tasks=[(row|{'out':f'genie/{row["id"]}_{mode}.csv'},mode) for row in stock
           for mode in ('data_bypass','all_phy_bypass')]
    start=perf_counter()
    with ThreadPoolExecutor(max_workers=5) as pool:
        rows=list(pool.map(execute,tasks))
    manifest=out/'manifest.json'
    manifest.write_text(json.dumps(rows,indent=2)+'\n')
    metrics={}
    for row in read_native(ROOT,manifest,460):
        assert row['arrival_verified'] and not row['issues']
        d=assess(row,12,(3,3))
        group=metrics.setdefault(row['arm'],{}).setdefault(row['rate'],Counter())
        group.update(episodes=1,compliant=d['compliant'],invalid=not d['valid'],
                     correct_with_valid=d['valid'] and d['approve'] and d['compliant'],
                     false=d['approve'] and not d['compliant'])
    (out/'results.json').write_text(json.dumps(metrics,indent=2)+'\n')
    print(json.dumps({'seconds':perf_counter()-start,'metrics':metrics}))

"""Paired native pilot and locked follow-up with original release clock."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
from itertools import product
import json,os
from pathlib import Path
import random,subprocess
from time import perf_counter

ROOT=Path(__file__).resolve().parent
LAB=Path('/home/vantai/research/simulators/ns-3-dev')
TBS_PARENT=ROOT.parents[1]/'2026-12-07_huong3_sys2_xhigh'/'native'
CFG=json.loads((ROOT/'grid.json').read_text())


def sha(path):
    with path.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def inputs(split):
    if split=='dev':
        origin=json.loads((TBS_PARENT/'pilot/manifest.json').read_text())
        old=[{k:r[k] for k in ('distance','rate','prefill','background','ns3_run','ns3_seed')}
             for r in origin if r['arm']=='stock' and r['rate']==4]
        fresh=[dict(distance=d,rate=4,background=b,prefill=p,ns3_run=CFG['pilot_first']+i,
                    ns3_seed=CFG['seed']) for i,(d,b,p,_) in enumerate(product(*CFG['fresh_axes'],range(2)))]
        # The last product dimension varies the RNG draw without changing the coordinates.
        return old+fresh,list(CFG['arms'])
    rng=random.Random(CFG['truth_draw'])
    draws=[]
    for i in range(CFG['truth_n']):
        d,b,p=[rng.choice(axes) for axes in CFG['fresh_axes']]
        draws.append(dict(distance=d,rate=4,prefill=p,background=b,
                          ns3_run=CFG['truth_first']+i,ns3_seed=CFG['seed']))
    return draws,json.loads((ROOT/'selected.json').read_text())['arms']


def capture(split, job):
    id,row,arm=job
    rbg,policy,model,budget,gate=CFG['arms'][arm]
    path=ROOT/split/f'{id:03d}_{arm}.csv'
    settings=dict(distance=row['distance'],rate=row['rate'],background=row['background'],prefill=row['prefill'],
                  run=row['ns3_run'],rngSeed=row['ns3_seed'],phyErrors=1,harq=1,
                  fading=LAB/'src/lte/model/fading-traces/fading_trace_EPA_3kmph.fad',
                  shared=1,bandwidth=50,sharedSpare=rbg,admission=policy,modelBytes=model,maxDeclines=budget,gateBytes=gate)
    with path.open('xb') as out,path.with_suffix('.stderr').open('xb') as err:
        subprocess.run([str(ROOT/'native'),*[f'--{key}={value}' for key,value in settings.items()]],
                       stdout=out,stderr=err,env=os.environ|{'LD_PRELOAD':str(ROOT/'partial.so')},
                       check=True,timeout=90)
    return dict(id=id,arm=arm,path=str(path.relative_to(ROOT)),sha256=sha(path),**row)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('split',choices=('dev','truth'))
    cli.add_argument('--workers',type=int,default=7)
    a=cli.parse_args()
    subprocess.run(['sha256sum','-c','lock.sha256'],cwd=ROOT,check=True)
    if a.split=='truth':
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True)
    out=ROOT/a.split
    out.mkdir()
    draws,arms=inputs(a.split)
    jobs=[(i,row,arm) for i,row in enumerate(draws) for arm in arms]
    start=perf_counter()
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        rows=list(pool.map(lambda j:capture(a.split,j),jobs))
    receipt=out/'manifest.json'
    receipt.write_text(json.dumps(rows,indent=2)+'\n')
    (out/'manifest.sha256').write_text(f'{sha(receipt)}  manifest.json\n')
    print(f'{a.split}: {len(rows)} arm-episodes, {perf_counter()-start:.2f}s')

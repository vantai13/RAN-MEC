"""Capture SYS5 candidate trajectories with app-release IDs before scoring."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
from itertools import product
import json
import os
from pathlib import Path
import subprocess
from time import perf_counter

ROOT = Path(__file__).resolve().parent
FADING = Path('/home/vantai/research/simulators/ns-3-dev/src/lte/model/fading-traces')
CHANNELS = {'EPA': 'fading_trace_EPA_3kmph.fad', 'EVA': 'fading_trace_EVA_60kmph.fad'}
ARMS = {f'{radio}{gap}':(radio,336+gap) for radio,gap in product(('inc','loan'),(0,4,8))}
ARMS['stay'] = ('inc',None)
PROFILES = [{'cpu':a,'wire':b,'prop':c} for a,b,c in (
    ([95,95],[75,75],[400,400]),([60,130],[135,55],[800,400]),
    ([130,60],[55,135],[400,800]),([55,150],[165,55],[900,400]))]
PANELS = {'pilot':(1095000,1),'dev':(1105000,6),'eval':(1205000,12)}


def digest(path):
    with path.open('rb') as inp:
        return file_digest(inp,'sha256').hexdigest()


def cases(panel):
    first,reps=PANELS[panel]
    for i,(profile,channel,rep) in enumerate(product(range(4),CHANNELS,range(reps))):
        offset=int(channel=='EVA')
        yield dict(id=i,run=first+i,profile=profile,channel=channel,
                   distance=(120,360,650)[(rep//2+profile+offset)%3],
                   rate=(3,4,5)[(rep//2+rep+profile)%3],
                   background=(rep//3+offset)%2,prefill=(rep+offset+profile)%3,
                   **PROFILES[profile])


def capture(case, arm, folder):
    radio,cutover=ARMS[arm]
    loan=radio=='loan'
    values={k:case[k] for k in ('run','distance','background','rate','prefill')}
    values.update(sys5=1,sys5Stay=int(cutover is None),edgeProfile=case['profile'],
                  rngSeed=742234,shared=1,bandwidth=50,sharedSpare=1,admission='none',
                  fading=FADING/CHANNELS[case['channel']],phyErrors=1,harq=1,
                  route='fixed',waitLimit=(cutover or 336)-336,
                  loanMode='queue' if loan else 'none',loanGroups=4 if loan else 0,
                  loanBudget=44,loanThreshold=2120,loanFit=1,loanFixedStart=356,loanEnd=368)
    path=folder/f"{case['id']:04d}_{arm}.csv"
    with path.open('xb') as out, path.with_suffix('.stderr').open('xb') as err:
        subprocess.run([str(ROOT/'native/native'),*(f'--{k}={v}' for k,v in values.items())],
                       env=os.environ|{'LD_PRELOAD':str(ROOT/'native/partial.so')},
                       stdout=out,stderr=err,check=True,timeout=100)
    return dict(case,arm=arm,radio=radio,cutover=cutover,path=path.name,sha256=digest(path))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('panel',choices=PANELS)
    parser.add_argument('--workers',type=int,default=8)
    args=parser.parse_args()
    if args.panel!='pilot':
        subprocess.run(['sha256sum','-c','lock.sha256'],cwd=ROOT,check=True)
    folder=ROOT/args.panel
    folder.mkdir()
    jobs=list(product(cases(args.panel),ARMS))
    start=perf_counter()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(lambda job:capture(*job,folder),jobs))
    manifest=folder/'manifest.json'
    manifest.write_text(json.dumps(results,indent=2)+'\n')
    (folder/'manifest.sha256').write_text(f'{digest(manifest)}  manifest.json\n')
    print(f'{args.panel}: {len(results)} arm-episodes in {perf_counter()-start:.1f}s',flush=True)


if __name__=='__main__':
    main()

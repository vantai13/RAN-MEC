"""New native episodes for paired RAN link-adaptation pilot and validation."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import file_digest
from itertools import product
import json
import os
from pathlib import Path
import random
import subprocess
from time import perf_counter

ROOT = Path(__file__).resolve().parent
CFG = json.loads((ROOT/'config.json').read_text())
ORIGINAL = ROOT.parents[1]/'2026-12-07_huong3_sys2'/'native'
NS3 = Path(os.environ.get('NS3_DIR','/home/vantai/research/simulators/ns-3-dev'))
FADING = {'epa':'fading_trace_EPA_3kmph.fad','eva':'fading_trace_EVA_60kmph.fad'}


def sha(path):
    with path.open('rb') as handle:
        return file_digest(handle,'sha256').hexdigest()


def scenarios(panel):
    if panel=='smoke':
        r=json.loads((ORIGINAL/'cal/manifest.json').read_text())[0]
        yield dict(r,arm='stock',cqi_cap=15)
        return
    axes=tuple(CFG["axes"])
    if panel=='explore':
        draws=product(*axes)
        start,fad,arms=CFG['explore_run'],'epa',list(CFG['arms'])
    else:
        sampler=random.Random(CFG[f'{panel}_seeds'])
        n=240 if panel=='truth' else 120
        draws=(tuple(sampler.choice(axis) for axis in (*axes[:3],CFG['truth_prefill'])) for _ in range(n))
        start,fad=CFG[f'{panel}_run'],'epa' if panel=='truth' else 'eva'
        arms=['stock',json.loads((ROOT/'selected.json').read_text())['arm']]
    for sid,(distance,rate,background,prefill) in enumerate(draws):
        for arm in arms:
            yield dict(id=sid,arm=arm,cqi_cap=CFG['arms'][arm][0], distance=distance,rate=rate,
                       background=background,prefill=prefill,ns3_run=start+sid,
                       ns3_seed=CFG['ns3_seed'],fading=fad)


def capture(row,panel):
    name=f"{row['id']:03d}_{row['arm']}"
    raw=ROOT/panel/(name+'.csv')
    radio=ROOT/panel/(name+'.feedback.csv')
    err=ROOT/panel/(name+'.stderr')
    config = {'distance':row['distance'],'rate':row['rate'],'background':row['background'],
              'prefill':row['prefill'],'shared':0,'bandwidth':25,'phyErrors':1,'harq':1,'scheduler':'rr',
              'run':row['ns3_run'],'rngSeed':row['ns3_seed'],
              'fading':NS3/'src/lte/model/fading-traces'/FADING[row['fading']],
              'cqiCap':row['cqi_cap'],'feedbackPath':radio,
              **dict(zip(('capQueueBytes','capRateMax','reactMs'),
                         CFG['arms'][row['arm']][1:],strict=True))}
    command=[str(ROOT/'native'),*[f'--{key}={value}' for key,value in config.items()]]
    with raw.open('xb') as stdout, err.open('xb') as stderr:
        p=subprocess.run(command,stdout=stdout,stderr=stderr,check=False,timeout=90)
    if p.returncode != 0:
        raise RuntimeError(f'ns-3 exit {p.returncode}: {err}')
    if panel=='smoke':
        assert sha(raw)==row['sha256'], 'Passive SAP altered old stdout'
    with raw.open(newline='') as stream:
        rows=sum(1 for _ in csv.DictReader(stream))
    return {**row,'path':str(raw.relative_to(ROOT)),'rows':rows,'sha256':sha(raw),
            'radio':str(radio.relative_to(ROOT)),'radio_sha256':sha(radio),'return_code':0,
            'bandwidth':25,'total_prb':50,'topology':'reserved50','topology_shared':False,
            'scheduler':'rr','stop_ms':460}


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('panel',choices=['smoke','explore','truth','shift'])
    cli.add_argument('--workers',type=int,default=5)
    args=cli.parse_args()
    subprocess.run(['sha256sum','-c','source.sha256'],cwd=ROOT,check=True)
    if args.panel in ('truth','shift'):
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True)
    out=ROOT/args.panel
    out.mkdir()
    t0=perf_counter()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        output=list(pool.map(lambda row:capture(row,args.panel),scenarios(args.panel)))
    manifest=out/'manifest.json'
    manifest.write_text(json.dumps(output,indent=2)+'\n')
    (out/'manifest.sha256').write_text(f'{sha(manifest)}  {manifest.name}\n')
    print(f'{args.panel}: {len(output)} cases, {sum(r["rows"] for r in output)} native events, {perf_counter()-t0:.2f}s')

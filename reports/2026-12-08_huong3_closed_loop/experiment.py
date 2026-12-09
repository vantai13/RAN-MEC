"""Capture paired route policies in native ns-3, then score from raw separately."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
from time import perf_counter

ROOT = Path(__file__).resolve().parent
NS3 = Path('/home/vantai/research/simulators/ns-3-dev')
MS = 1_000_000
RATE_CHOICES = (3, 4, 5)
ARMS = {
    'stock': ('always', 0, 0, 100, 0, 0),
    'stock_wait8': ('fixed', 8, 0, 100, 0, 0),
    'radio_now': ('always', 0, 0, 100, 1, 0),
    'radio3_now': ('always', 0, 0, 100, 1, 3000),
    **{f'radio3_fixed{d}': ('fixed', d, 0, 100, 1, 3000) for d in (1, 2, 3, 4, 6, 8)},
    **{f'radio3_q{q}': ('queue', 8, q, 100, 1, 3000) for q in (0, 1060, 2120, 4240, 6360)},
    **{f'radio3_p{q}_m{m}': ('predict', 8, q, m, 1, 3000)
       for q, m in product((2120, 4240, 6360), (90, 100))},
}
FADING = {'EPA': 'fading_trace_EPA_3kmph.fad', 'EVA': 'fading_trace_EVA_60kmph.fad'}


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def cases(first, repeat, channel, high_only=False):
    axes = ((120, 360, 650), (0, 1), (0, 1, 2), RATE_CHOICES, range(repeat))
    rows = []
    for i, (distance, background, prefill, rate, rep) in enumerate(product(*axes)):
        if not high_only or (prefill == 2 and rate == 4):
            rows.append(dict(id=i, distance=distance, background=background, prefill=prefill,
                             rate=rate, run=first+i, rep=rep, channel=channel))
    return rows


def capture(row, arm, folder, control_delay, *, binary_dir=ROOT/"native", extra=None):
    route, delay, threshold, margin, spare, activate = ARMS[arm]
    settings = {k: row[k] for k in ('distance','background','prefill','rate','run')}
    available = tuple((NS3/'src/lte/model/fading-traces').glob('*.fad'))
    fading = next(p for p in available if p.name == FADING[row['channel']])
    settings.update(rngSeed=742234, fading=fading, phyErrors=1, harq=1, shared=1, bandwidth=50,
                    sharedSpare=spare, admission='burst' if spare else 'none', modelBytes=2340,
                    gateBytes=10_000 if spare else 0, maxDeclines=7 if spare else 0,
                    activateDelay=activate, route=route, waitLimit=delay, threshold=threshold,
                    serviceMargin=margin, controlDelayUs=control_delay)
    settings.update(extra or {})
    path = folder/f"{row['id']:04d}_{arm}.csv"
    with path.open('xb') as out, path.with_suffix('.stderr').open('xb') as err:
        subprocess.run([str(binary_dir/'native'), *(f'--{k}={v}' for k,v in settings.items())],
                       env=os.environ|{'LD_PRELOAD':str(binary_dir/'partial.so')},
                       stdout=out, stderr=err, check=True, timeout=100)
    return dict(row, arm=arm, control_delay=control_delay, path=path.name, sha256=sha(path))


def score_trace(row, path):
    assert sha(path) == row['sha256']
    tx, rx, arrivals, competitor, competing_rx, plan = {}, {}, {}, {}, {}, {}
    qbytes, grants, pre = {}, {}, {}
    observations = []
    switch = None
    for e in csv.DictReader(path.read_text().splitlines()):
        kind = e['kind']
        t, seq, site, rnti, amount = (int(e[k]) for k in ('t_ns','seq','site','rnti','bytes'))
        if kind == 'plan':
            plan[seq] = amount
        if kind in ('tx','decline'):
            assert seq not in tx
            tx[seq] = (t, site, kind == 'decline')
        elif kind == 'reassemble':
            assert seq not in rx
            rx[seq] = t
        elif kind == 'ing':
            arrivals[seq] = t
            qbytes[seq] = amount
        elif kind == 'piece':
            qbytes[seq] -= amount
            assert qbytes[seq] >= 0
        elif kind == 'drop':
            qbytes[seq] = 0
        elif kind == 'dci_new' and site == 0:
            grants[t//MS]=amount
        elif kind == 'bg_tx':
            competitor[seq]=t
        elif kind == 'bg_rx':
            competing_rx[seq]=t
        elif kind == 'observe':
            observations.append([t, seq, site, rnti, amount])
            if row['control_delay'] == 0:
                assert seq == sum(qbytes.values())
                expected = [grants[i] for i in range(t//MS-8,t//MS) if i in grants]
                assert rnti == len(expected)
                assert amount == (sum(expected)*ARMS[row['arm']][3]//(100*len(expected)) if expected else 0)
        elif kind == 'switch':
            assert switch is None and len(observations)>0
            assert t == seq*MS+100 and site in (1,2) and amount == seq - 336
            switch = (t, amount, site == 2)
        if t < 336*MS and kind not in ('observe','switch'):
            pre.setdefault(t,[]).append((kind,seq,site,rnti,amount))
    assert switch is not None and all((site==1)==(t>switch[0]) for t,site,_ in tx.values())
    cohort = {i:t for i,(t,_,_) in tx.items() if 320*MS <= t < 368*MS}
    assert len(cohort)==sum(plan.values())
    late = {i for i,(t,_,_) in tx.items() if rx.get(i, float('inf'))-t>12*MS}
    declines = {i for i,(_,_,d) in tx.items() if d}
    assert declines <= cohort.keys() and declines <= late and not declines.intersection(arrivals)
    assert len(declines) <= len(cohort)//20
    assert all((i in arrivals) != d for i,(t,site,d) in tx.items() if 320*MS<=t<368*MS)
    b = [i for i,t in competitor.items() if 320*MS <= t < 388*MS]
    return dict(row, offered=len(cohort), late=len(late & cohort.keys()), declined=len(declines),
                compliant=20*len(late & cohort.keys())<=len(cohort), wait=switch[1], forced=switch[2],
                t_switch=switch[0], observations=observations,
                old_320=sorted(i for i in late if tx[i][0]<320*MS),
                old_336=sorted(i for i in late if tx[i][0]<336*MS),
                bg_late=sum(competing_rx.get(i,float('inf'))-competitor[i]>12*MS for i in b),
                bg_rx=sum(320*MS<=t<388*MS for t in competing_rx.values()),
                offered_signature=hashlib.sha256(repr([(i,t) for i,(t,_,_) in tx.items()]).encode()).hexdigest(),
                decline_signature=hashlib.sha256(repr(sorted(declines)).encode()).hexdigest(),
                pre_signature=hashlib.sha256(repr(pre).encode()).hexdigest())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('capture','score'))
    p.add_argument('folder')
    p.add_argument('--first',type=int,default=810000)
    p.add_argument('--repeat',type=int,default=1)
    p.add_argument('--channel',choices=tuple(FADING),default='EPA')
    p.add_argument('--arms',nargs='+',choices=tuple(ARMS),default=list(ARMS))
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--control-delay',type=int,default=0)
    a=p.parse_args()
    folder=ROOT/a.folder
    if a.action=='capture':
        folder.mkdir()
        jobs=[(r,k) for r in cases(a.first,a.repeat,a.channel) for k in a.arms]
        tick=perf_counter()
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            manifest=list(pool.map(lambda rk:capture(*rk,folder,a.control_delay),jobs))
        path=folder/'manifest.json'
        path.write_text(json.dumps(manifest,indent=2)+'\n')
        (folder/'manifest.sha256').write_text(f'{sha(path)}  manifest.json\n')
        print(f'{len(manifest)} episodes in {perf_counter()-tick:.2f}s')
    else:
        subprocess.run(['sha256sum','-c','manifest.sha256'],cwd=folder,check=True)
        rows=json.loads((folder/'manifest.json').read_text())
        with (folder/'scored.jsonl').open('x') as f:
            for row in rows:
                f.write(json.dumps(score_trace(row,folder/row['path']),separators=(',',':'))+'\n')


if __name__=='__main__':
    main()

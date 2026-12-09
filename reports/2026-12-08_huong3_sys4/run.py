"""Native SYS4 arm capture. The old scoring module is deliberately unused here."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
PRE = ROOT.parent / '2026-12-08_huong3_ack_cutover'
sys.path[:0] = [str(PRE), str(ROOT.parent / '2026-12-08_huong3_closed_loop')]
import experiment

# For an arm, specify only changes to the unchanged v07 lending configuration.
ARMS = {'incumbent': {'loanGroups': 0}, 'expiry': {'loanFixedStart': 348}, 'local_expiry': {'localExpiry': 1},
        'ideal': {'retireGate': 1, 'roundTripUs': 0, 'eventReceiver': 1},
        **{f'rtt{t}': {'retireGate': 1, 'roundTripUs': t}
           for t in (0, 500, 1000, 2000, 4000, 8000)},
        'lost': {'retireGate': 1, 'roundTripUs': 1000, 'loseRetirement': 1},
        'mac0': {'macDrain': 1}, 'mac2': {'macDrain': 1, 'macGapUs': 2000}}
for name in ARMS:
    experiment.ARMS[name] = experiment.ARMS['radio3_now']


def capture(row, arm, folder):
    extra = dict(loanMode='queue', loanGroups=4, loanBudget=44, loanThreshold=2120,
                 loanFixedStart=336, loanFit=1, loanCap=0, sourceReserve=16,
                 olderSlots=row['older'], burstShift=row['shift'], latePackets=row['volume'])
    extra.update(ARMS[arm])
    return experiment.capture(row, arm, folder, 0, binary_dir=ROOT/'native', extra=extra)


def cases(first, kind):
    base = [r for k, c in enumerate(('EPA','EVA'))
            for r in experiment.cases(first+k*10000, 1, c)]
    configs = [(0,0,32)] if kind=='mixed' else [
        (0,0,32),(2,0,32),(4,0,32),(0,-8,32),(0,-4,32),
        (0,4,32),(0,8,32),(0,0,16),(0,0,24)]
    out=[]
    for (older,shift,volume), row in product(configs,base):
        if kind=='sensitivity' and row['prefill']!=2:
            continue
        out.append(dict(row,id=len(out),older=older,shift=shift,volume=volume))
    return out


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('name')
    p.add_argument('--kind',choices=('mixed','sensitivity'),default='mixed')
    p.add_argument('--first',type=int,required=True)
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--arms',nargs='+',choices=tuple(ARMS),default=list(ARMS))
    p.add_argument('--lock',type=Path)
    a=p.parse_args()
    if a.lock:
        subprocess.run(['sha256sum','-c',str(a.lock)],cwd=ROOT,check=True)
    folder=ROOT/a.name
    folder.mkdir()
    jobs=list(product(cases(a.first,a.kind),a.arms))
    start=time.perf_counter()
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        results=list(pool.map(lambda pair:capture(*pair,folder),jobs))
    receipt=folder/'manifest.json'
    receipt.write_text(json.dumps(results,indent=2)+'\n')
    (folder/'manifest.sha256').write_text(f'{experiment.sha(receipt)}  manifest.json\n')
    print(f'{len(results)} arm-episodes in {time.perf_counter()-start:.1f}s')

if __name__=='__main__':
    main()

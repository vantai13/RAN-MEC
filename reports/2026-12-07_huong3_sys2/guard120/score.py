"""Score the frozen ladder, with reusable event checks and a separate raw implementation."""
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
sys.path.insert(0,str(BASE/'frontier'))
sys.path.insert(1,str(BASE/'audit'))
from evaluate import (ALPHA, LADDER, aggregate, assess, conformal, score, check_panel)
from events import read_native
from native_packets import from_events, literal_fifo
from replay import independent_score, valid

DEADLINES = (8,12,20)


def read(split):
    native_dir = BASE/'native'
    return list(read_native(native_dir,native_dir/split/'manifest.json',460))


def audit(row):
    rec = from_events(BASE/'native'/row['path'],row['sha256'])
    assert rec['plan_matches'] and not row['issues']
    assert row['q_tx'] == rec['qtx'] and row['q_if'] == rec['qif']
    assert row['distance'] == 120 and row['bandwidth'] == 25 and row['topology'] == 'reserved50'
    return rec


def calibration(rows):
    samples = []
    for row in rows:
        value = score(row)
        other = independent_score(audit(row))
        assert value == other or (other == 99 and value == float('inf'))
        samples.append(value)
    rank,value = conformal(samples,ALPHA)
    return {'rank': rank, 'histogram': dict(Counter(map(str,samples))),
            'pair': LADDER[value] if value != float('inf') else None,
            'runs': sorted(row['ns3_run'] for row in rows), 'audited': len(rows)}


def evaluate(rows, calibrated):
    pair = calibrated['pair']
    dl = {d:[] for d in DEADLINES}
    for row in rows:
        rec = audit(row)
        for d in DEADLINES:
            outcome = assess(row,d,pair)
            assert outcome['compliant'] == rec['compliant'][d] and outcome['packet_misses'] == rec['misses'][d]
            if pair is not None:
                k,tail = pair
                assert outcome['valid'] == valid(rec,k,tail)
                if d > tail:
                    bound = literal_fifo(rec['plan'],rec['qtx'],[k]*68,d-tail)
                    assert outcome['bound'] == bound and outcome['approve'] == (20*bound<=rec['n'])
            dl[d].append({**outcome,'q_tx':row['q_tx'],'q_if':row['q_if']})
    return {d:aggregate(items) for d,items in dl.items()}


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('action',choices=('cal','truth'))
    args = cli.parse_args()
    subprocess.run(['sha256sum','-c','source.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    if args.action == 'truth':
        subprocess.run(['sha256sum','-c','truth.sha256'],cwd=ROOT,check=True,stdout=sys.stderr)
    data = read(f'guard120_{args.action}')
    runs = check_panel(data,160)
    if args.action == 'cal':
        result = calibration(data)
    else:
        pre = json.loads((ROOT/'calibration.json').read_text())
        assert runs.isdisjoint(pre['runs'])
        result = evaluate(data,pre)
    print(json.dumps(result,indent=2))

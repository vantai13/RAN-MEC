"""Audit the fixed RSRP receiver guard from native+sidecar manifests."""
import argparse
from collections import Counter,defaultdict
import csv
import hashlib
import json
from pathlib import Path
import sys

LOOP = Path(__file__).resolve().parent
SYS2 = LOOP.parent/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'audit'))
from native_packets import from_events, literal_fifo

LIMIT_W = 10**((-88-30)/10)


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def loads(path):
    return json.loads(path.read_text())


def gate_row(row, issued):
    short = literal_fifo(row['plan'],row['qtx'],[3]*68,9)
    compliant = row['compliant'][12]
    valid = row['min_whole_supported'] >= 3 and row['maximum_tail_ns'] <= 3_000_000 and row['stage1_drops'] == 0
    approve = 20*short <= row['n'] and issued
    assert not (approve and valid and not compliant)
    return Counter(episodes=1,issued=issued,compliant=compliant,
                   issued_invalid=issued and not valid,issued_compliant=issued and compliant,
                   correct=approve and compliant,correct_and_valid=approve and compliant and valid,
                   false=approve and not compliant,approved_invalid=approve and not valid)


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('native',type=Path)
    cli.add_argument('split')
    cli.add_argument('sidecar',type=Path)
    args=cli.parse_args()
    records=loads(args.native/args.split/'manifest.json')
    extra={r['id']:r for r in loads(args.sidecar/'manifest.json')}
    counter=Counter()
    by_distance=defaultdict(Counter)
    decisions=[]
    assert len(records)==len(extra)
    for record in records:
        side=extra[record['id']]
        assert record['sha256']==side['original_stdout_sha256']==side['stdout_sha256']
        assert record['ns3_run']==side['ns3_run']
        assert side['stdout_verified']
        side_path=args.sidecar/side['telemetry']
        assert sha(side_path)==side['telemetry_sha256']
        with side_path.open(newline='') as handle:
            readings=[(int(r['t_ns']),float(r['rsrp_w'])) for r in csv.DictReader(handle)]
        assert all(t<=310_000_000 for t,_ in readings)
        values=[v for t,v in readings if t>=290_000_000]
        keep=len(values)>=4 and min(values)>=LIMIT_W
        raw=from_events(args.native/record['path'],record['sha256'])
        assert raw['plan_matches']
        ranked=gate_row(raw,keep)
        counter.update(ranked)
        by_distance[record['distance']].update(ranked)
        if keep:
            decisions.append(record['id'])
    print(json.dumps({'total':dict(counter),'by_distance':by_distance,'issued_ids':decisions},indent=2))


if __name__=='__main__':
    main()

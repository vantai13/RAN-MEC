"""Post-run diagnostic of every competing release, including the pre-window cohort."""
from collections import defaultdict
import csv
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
D=12_000_000


def truth(path):
    releases = {}
    deliveries = {}
    for r in csv.DictReader(path.open()):
        if r['kind']=='bg_tx':
            releases[int(r['seq'])]=int(r['t_ns'])
        elif r['kind']=='bg_rx':
            deliveries[int(r['seq'])]=int(r['t_ns'])
    return releases,{seq for seq,t in releases.items() if deliveries.get(seq,float('inf'))-t<=D}


def compare(folder):
    path=ROOT/folder
    records=json.loads((path/'manifest.json').read_text())
    by_id=defaultdict(dict)
    for r in records:
        by_id[r['id']][r['arm']]=truth(path/r['path'])
    out=defaultdict(lambda:[0,0,0,0])
    for arms in by_id.values():
        tx, ok=arms['radio3_now']
        for a,(received, success) in arms.items():
            assert received==tx
            harmed=ok-success
            recovered=success-ok
            out[a][0]+=len(harmed)
            out[a][1]+=len(recovered)
            out[a][2]+=sum(tx[i]<320_000_000 for i in harmed)
            out[a][3]+=sum(tx[i]>=388_000_000 for i in harmed)
    return {a:dict(zip(('reversed_all','recovered_all','reversed_before_primary','reversed_after_primary'),v))
            for a,v in out.items()}


if __name__=='__main__':
    print(json.dumps({n:compare(n) for n in sys.argv[1:]},indent=2))

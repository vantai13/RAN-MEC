"""Find the first competitor harm in each paired scenario."""
import csv
import json
from pathlib import Path
import sys
from collections import defaultdict

ROOT=Path(__file__).resolve().parent


def trace(path):
    tx,rx,grants={}, {}, defaultdict(list)
    for r in csv.DictReader(path.open()):
        k=r['kind']
        t,i,site,_,size=(int(r[c]) for c in ('t_ns','seq','site','rnti','bytes'))
        if k=='bg_tx':
            tx[i]=t
        elif k=='bg_rx':
            rx[i]=t
        elif (k.startswith('prb_') or k.startswith('dci_')) and site==1:
            grants[t].append((k,size))
    return tx,rx,grants


def diagnose(name):
    reader=ROOT/name
    records={(r['id'],r['arm']):r for r in json.loads((reader/'manifest.json').read_text())}
    losses=[]
    for i,a in records:
        if a!='queue_g3_b44_t324_fit':
            continue
        base=records[i,'radio3_now']
        treated=records[i,a]
        tx,br,bg=trace(reader/base['path'])
        tt,tr,tg=trace(reader/treated['path'])
        assert tx==tt
        harm=[s for s,t in tx.items() if 320_000_000<=t<388_000_000 and
              br.get(s,float('inf'))<=t+12_000_000<tr.get(s,float('inf'))]
        if not harm:
            continue
        start=tx[harm[0]]
        end=tx[harm[-1]]+18_000_000
        losses.append(dict(config={k:v for k,v in base.items() if k not in ('sha256','path')},
                      harmful_packets=[dict(seq=s,tx=tx[s],stock=br.get(s),treat=tr.get(s)) for s in harm],
                      base_grants={t:g for t,g in bg.items() if start-1_000_000<=t<=end},
                      late_grants={t:g for t,g in tg.items() if start-1_000_000<=t<=end}))
    return losses


if __name__=='__main__':
    print(json.dumps({name:diagnose(name) for name in sys.argv[1:]},indent=2))

"""Protected-UE HARQ retransmissions and TB sizes in [332,368) ms by arm, gate-open episodes only.
Usage: python3 -I harq_by_arm.py PANEL_DIR"""
import json, sys
from pathlib import Path
from collections import defaultdict, Counter
MS = 1_000_000
p = Path(sys.argv[1])
man = json.loads((p / 'manifest.json').read_text())
gate = {}
for r in man:
    if r['arm'] == 'radio3_now':
        gate[r['id']] = r['prefill'] == 2
retx = defaultdict(int); newtx = defaultdict(int); tbs = defaultdict(Counter); eps = defaultdict(int)
for r in man:
    if not gate[r['id']] or r['background'] != 0:
        continue
    eps[r['arm']] += 1
    for line in (p / r['path']).open():
        k, t, s, site, rn, b = line.rstrip('\n').split(',')
        if k not in ('dci_new', 'dci_retx') or site != '0':
            continue
        t = int(t)
        if not (332 * MS <= t < 368 * MS):
            continue
        if k == 'dci_retx':
            retx[r['arm']] += 1
        else:
            newtx[r['arm']] += 1
            tbs[r['arm']][int(b)] += 1
for a in eps:
    top = ', '.join(f'{k}B:{v}' for k, v in tbs[a].most_common(4))
    print(f'{a:16s} episodes {eps[a]:3d} new TB {newtx[a]:5d} HARQ retx {retx[a]:4d} rate {retx[a]/max(newtx[a],1):.4f}  top TBS {top}')

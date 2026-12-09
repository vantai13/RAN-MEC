"""Gate-open episodes: are data-path events identical to the incumbent before the first
enabled loan, for each lending arm? Usage: python3 -I prefix_check.py PANEL_DIR"""
import json, sys
from pathlib import Path
from collections import defaultdict
DATA = {'tx','decline','ing','piece','reassemble','rx','bg_tx','bg_rx','dci_new','dci_retx','prb_new','prb_retx','mac','pdu','overhead','bsr'}
def read(p):
    out = []
    for line in p.open():
        k, t, s, site, rn, b = line.rstrip('\n').split(',')
        if k == 'kind': continue
        out.append((k, int(t), int(s), int(site), int(rn), int(b)))
    return out
p = Path(sys.argv[1]); man = json.loads((p/'manifest.json').read_text())
by = defaultdict(dict)
for r in man: by[r['id']][r['arm']] = r
ok = defaultdict(int); bad = defaultdict(list); first_divergence_before_loan = 0
for i, arms in by.items():
    if arms['radio3_now']['prefill'] != 2: continue
    ref = [x for x in read(p/arms['radio3_now']['path']) if x[0] in DATA]
    for a, r in arms.items():
        if a == 'radio3_now': continue
        rows = read(p/r['path'])
        start = next((x[1] for x in rows if x[0]=='loan' and x[3]==1), 10**12)
        mine = [x for x in rows if x[0] in DATA and x[1] < start]
        theirs = [x for x in ref if x[1] < start]
        if mine == theirs: ok[a] += 1
        else: bad[a].append(i)
print({a: ok[a] for a in ok}, {a: bad[a][:5] for a in bad})

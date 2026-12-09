"""Which coordinates carry the compliance changes vs the incumbent (uses scored.jsonl labels,
whose totals were reproduced independently by rescore_receiver.py).
Usage: python3 -I gains_by_coordinate.py PANEL_DIR"""
import json, sys
from collections import defaultdict
from pathlib import Path
p = Path(sys.argv[1])
rows = [json.loads(l) for l in (p / 'scored.jsonl').open()]
lab = defaultdict(dict); meta = {}
for r in rows:
    lab[r['arm']][r['id']] = (r['compliant'], r['late'], r['offered'])
    meta[r['id']] = (r['distance'], r['background'], r['prefill'], r['rate'], r['rep'])
for arm in ('fixed332', 'timed340_g4', 'expiry_g4', 'ack1000_g4_r16'):
    ch = []
    for i, (c, l, o) in lab[arm].items():
        c0, l0, _ = lab['radio3_now'][i]
        if c != c0:
            ch.append((meta[i], 'gain' if c else 'loss', l0, l, o))
    coords = {m[:4] for m, *_ in ch}
    print(arm, len(ch), 'changes over', len(coords), 'coordinates')
    for x in sorted(ch):
        print('   ', x)
# gate-open margin: late minus allowed under incumbent
print('gate-open incumbent slack (allowed misses - late), by rate:')
for rate in (3, 4, 5):
    s = sorted(o // 20 - l for i, (c, l, o) in lab['radio3_now'].items() if meta[i][2] == 2 and meta[i][3] == rate)
    print('  rate', rate, s)

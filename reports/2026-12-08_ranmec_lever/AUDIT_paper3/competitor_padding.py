"""Share of the competitor's RR allocation actually used (bg0 vs bg1), incumbent arm.
Usage: python3 -I competitor_padding.py PANEL_DIR"""
import json, sys
from pathlib import Path
from collections import defaultdict
MS = 1_000_000
p = Path(sys.argv[1])
man = json.loads((p / 'manifest.json').read_text())
acc = defaultdict(lambda: [0, 0, 0])
for r in man:
    if r['arm'] != 'radio3_now':
        continue
    tbs = rx = 0
    for line in (p / r['path']).open():
        k, t, s, site, rn, b = line.rstrip('\n').split(',')
        if k == 'kind':
            continue
        t = int(t)
        if not (320 * MS <= t < 368 * MS):
            continue
        if k == 'dci_new' and site == '1':
            tbs += int(b)
        elif k == 'bg_rx':
            rx += 1
    a = acc[r['background']]
    a[0] += tbs; a[1] += rx * 530; a[2] += 1
for bg, (tbs, used, n) in sorted(acc.items()):
    print(f'background {bg}: episodes {n}, competitor TBS bytes {tbs}, delivered RLC bytes approx {used}, used share {used / tbs:.3f}')

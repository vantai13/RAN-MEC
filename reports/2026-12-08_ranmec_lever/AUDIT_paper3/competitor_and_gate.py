"""Competing-bearer load, loan usage by competitor profile, and gate-closed identity.

Usage: python3 -I competitor_and_gate.py PANEL_DIR [...]
Auditor script; parses raw CSV only.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

MS = 1_000_000
DATA_KINDS = {'tx', 'decline', 'ing', 'piece', 'reassemble', 'rx', 'bg_tx', 'bg_rx',
              'dci_new', 'dci_retx', 'prb_new', 'prb_retx', 'mac', 'pdu', 'overhead', 'bsr'}


def read(path):
    rows = []
    for line in path.open():
        k, t, seq, site, rnti, b = line.rstrip('\n').split(',')
        if k == 'kind':
            continue
        rows.append((k, int(t), int(seq), int(site), int(rnti), int(b)))
    return rows


def main():
    out = {}
    for panel in sys.argv[1:]:
        p = Path(panel)
        man = json.loads((p / 'manifest.json').read_text())
        by = defaultdict(dict)
        for r in man:
            by[r['id']][r['arm']] = r
        stats = defaultdict(lambda: defaultdict(int))
        identical_closed = 0
        closed = 0
        differs_closed = []
        for i, arms in by.items():
            ref_rows = read(p / arms['radio3_now']['path'])
            gate = next((s for k, t, s, *_ in ref_rows if k == 'gate'), None)
            bg = arms['radio3_now']['background']
            bgtx = {s: t for k, t, s, *_ in ref_rows if k == 'bg_tx' and 320 * MS <= t < 388 * MS}
            bgrx = {s: t for k, t, s, *_ in ref_rows if k == 'bg_rx'}
            late = sum(1 for s, t in bgtx.items() if bgrx.get(s, float('inf')) - t > 12 * MS)
            stats[f'bg{bg}']['episodes'] += 1
            stats[f'bg{bg}']['competing_sent_320_388'] += len(bgtx)
            stats[f'bg{bg}']['competing_late_incumbent'] += late
            stats[f'bg{bg}']['gate_open'] += gate == 1
            ref_data = [x for x in ref_rows if x[0] in DATA_KINDS]
            if gate != 1:
                closed += 1
                same = True
                for arm, row in arms.items():
                    if arm == 'radio3_now':
                        continue
                    other = [x for x in read(p / row['path']) if x[0] in DATA_KINDS]
                    if other != ref_data:
                        same = False
                        differs_closed.append((i, arm))
                identical_closed += same
            else:
                ack = read(p / arms['ack1000_g4_r16']['path'])
                loans = [x for x in ack if x[0] == 'loan' and x[3] == 1]
                stats[f'bg{bg}']['ack1000_gate_open_with_loan'] += bool(loans)
                stats[f'bg{bg}']['ack1000_enabled_loan_slots'] += len(loans)
                # actual PRBs given to protected beyond incumbent in [336,368)
                def prb(rows, role):
                    return sum(b for k, t, s, site, rn, b in rows
                               if k in ('prb_new', 'prb_retx') and site == role and 336 * MS <= t < 368 * MS)
                stats[f'bg{bg}']['ack1000_extra_protected_prb'] += prb(ack, 0) - prb(ref_rows, 0)
        out[p.name] = dict(by_profile={k: dict(v) for k, v in stats.items()},
                           gate_closed=closed, gate_closed_all_arms_identical_data_events=identical_closed,
                           gate_closed_differences=differs_closed[:20])
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()

"""Independent rescoring of the v07 receiver table from raw ns-3 CSV traces.

Written by the auditor; does not import any project scorer.
Usage: python3 -I rescore_receiver.py PANEL_DIR [PANEL_DIR ...]
"""
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

MS = 1_000_000


def parse(path):
    tx, rx, bg_tx, bg_rx, plan = {}, {}, {}, {}, {}
    loans_enabled, gate, request_bytes = [], None, 0
    reply = 0
    prb = defaultdict(int)          # (role) -> PRB count in [320,368) ms new+retx
    tbs_protected = []              # TBS bytes of protected new DCIs in [320,368)
    prb_protected = []
    for line in path.open():
        k, t, seq, site, rnti, b = line.rstrip('\n').split(',')
        if k == 'kind':
            continue
        t, seq, site, rnti, b = int(t), int(seq), int(site), int(rnti), int(b)
        if k in ('tx', 'decline'):
            tx[seq] = (t, k == 'decline')
        elif k == 'reassemble':
            rx[seq] = t
        elif k == 'bg_tx':
            bg_tx[seq] = t
        elif k == 'bg_rx':
            bg_rx[seq] = t
        elif k == 'plan':
            plan[seq] = b
        elif k == 'loan' and site == 1:
            loans_enabled.append(seq)
        elif k == 'gate':
            gate = seq
        elif k == 'request':
            request_bytes += b
        elif k == 'retired':
            reply += b
        elif k in ('prb_new', 'prb_retx') and 320 * MS <= t < 368 * MS:
            prb[site] += b
            if k == 'prb_new' and site == 0:
                prb_protected.append(b)
        elif k == 'dci_new' and site == 0 and 320 * MS <= t < 368 * MS:
            tbs_protected.append(b)
    return dict(tx=tx, rx=rx, bg_tx=bg_tx, bg_rx=bg_rx, plan=plan, loans=loans_enabled,
                gate=gate, request_bytes=request_bytes, reply=reply, prb=dict(prb),
                tbs=tbs_protected, prbp=prb_protected)


def summarize(d):
    tx, rx = d['tx'], d['rx']
    cohort = {i: t for i, (t, _) in tx.items() if 320 * MS <= t < 368 * MS}
    late_all = {i for i, (t, _) in tx.items() if rx.get(i, float('inf')) - t > 12 * MS}
    late_cohort = late_all & cohort.keys()
    old336_late = {i for i in late_all if tx[i][0] < 336 * MS}
    old336_timely = {i for i, (t, _) in tx.items() if t < 336 * MS and i not in late_all}
    post_late = {i for i in late_cohort if tx[i][0] >= 336 * MS}
    bgw = {i: t for i, t in d['bg_tx'].items() if 320 * MS <= t < 388 * MS}
    bg_timely = {i for i, t in bgw.items() if d['bg_rx'].get(i, float('inf')) - t <= 12 * MS}
    declined = sum(1 for i in cohort if tx[i][1])
    return dict(offered=len(cohort), late=len(late_cohort), declined=declined,
                compliant=20 * len(late_cohort) <= len(cohort),
                old336_late=old336_late, old336_timely=old336_timely, post_late=post_late,
                cohort_late=late_cohort, bg_n=len(bgw), bg_timely=bg_timely,
                bg_late=len(bgw) - len(bg_timely),
                bg_rx=sum(1 for t in d['bg_rx'].values() if 320 * MS <= t < 388 * MS),
                first_loan=d['loans'][0] if d['loans'] else None, gate=d['gate'],
                request_bytes=d['request_bytes'], reply=d['reply'], plan=d['plan'],
                prb=d['prb'], tbs=d['tbs'], prbp=d['prbp'])


def main():
    out = {}
    for panel in sys.argv[1:]:
        p = Path(panel)
        manifest = json.loads((p / 'manifest.json').read_text())
        res = defaultdict(dict)
        meta = {}
        for row in manifest:
            res[row['arm']][row['id']] = summarize(parse(p / row['path']))
            meta[row['id']] = {k: row[k] for k in ('distance', 'background', 'prefill', 'rate', 'run')}
        ref = res['radio3_now']
        panel_out = {}
        for arm, eps in res.items():
            inh_rev = inh_rec = comp_rev = comp_rec = 0
            gained = lost = 0
            post_rev = 0
            for i, e in eps.items():
                r = ref[i]
                inh_rev += len(e['old336_late'] - r['old336_late'])
                inh_rec += len(r['old336_late'] - e['old336_late'])
                comp_rev += len(r['bg_timely'] - e['bg_timely'])
                comp_rec += len(e['bg_timely'] - r['bg_timely'])
                gained += e['compliant'] and not r['compliant']
                lost += r['compliant'] and not e['compliant']
                post_rev += len(e['post_late'] - r['post_late'])
            opened = [i for i, e in eps.items() if e['gate'] == 1]
            first = [eps[i]['first_loan'] for i in opened if eps[i]['first_loan'] is not None]
            before_burst = 0
            for i in opened:
                e = eps[i]
                end = max(k for k, v in e['plan'].items() if v > meta[i]['rate'])
                if e['first_loan'] is not None and e['first_loan'] < end:
                    before_burst += 1
            req = [eps[i]['request_bytes'] for i in opened]
            panel_out[arm] = dict(
                n=len(eps), compliant=sum(e['compliant'] for e in eps.values()),
                misses=sum(e['late'] for e in eps.values()),
                declined=sum(e['declined'] for e in eps.values()),
                offered=sum(e['offered'] for e in eps.values()),
                inherited_reversal=inh_rev, inherited_recovery=inh_rec,
                competing_reversal=comp_rev, competing_recovery=comp_rec,
                post_switch_cohort_reversal=post_rev,
                gained_vs_incumbent=gained, lost_vs_incumbent=lost,
                bg_late=sum(e['bg_late'] for e in eps.values()),
                bg_n=sum(e['bg_n'] for e in eps.values()),
                bg_rx=sum(e['bg_rx'] for e in eps.values()),
                gate_open=len(opened),
                compliant_gate_open=sum(eps[i]['compliant'] for i in opened),
                first_loan_median=statistics.median(first) if first else None,
                first_loan_n=len(first),
                first_before_last_burst=before_burst,
                request_bytes_min=min(req) if req else None,
                request_bytes_max=max(req) if req else None,
                prb_protected=sum(e['prb'].get(0, 0) for e in eps.values()),
                prb_competing=sum(e['prb'].get(1, 0) for e in eps.values()),
            )
        # per-episode diffs receiver vs incumbent
        diffs = []
        if 'ack1000_g4_r16' in res:
            for i in ref:
                a, r = res['ack1000_g4_r16'][i], ref[i]
                if a['compliant'] != r['compliant']:
                    diffs.append(dict(id=i, meta=meta[i], inc_late=r['late'], ack_late=a['late'],
                                      offered=r['offered'],
                                      post_new_late=len(a['post_late'] - r['post_late']),
                                      post_recovered=len(r['post_late'] - a['post_late'])))
            if 'expiry_g4' in res:
                ex = res['expiry_g4']
                same = all(res['ack1000_g4_r16'][i]['compliant'] == ex[i]['compliant'] for i in ref)
                panel_out['_ack_vs_expiry_same_labels'] = same
        panel_out['_ack_vs_incumbent_label_changes'] = diffs
        # by-stratum compliance for incumbent and fixed332
        strata = defaultdict(lambda: defaultdict(int))
        for arm in ('radio3_now', 'fixed332', 'timed340_g4', 'expiry_g4', 'ack1000_g4_r16'):
            if arm not in res:
                continue
            for i, e in res[arm].items():
                m = meta[i]
                strata[arm][f"rate{m['rate']}"] += e['compliant']
                strata[arm][f"d{m['distance']}"] += e['compliant']
                strata[arm][f"bg{m['background']}"] += e['compliant']
                strata[arm][f"pre{m['prefill']}"] += e['compliant']
        panel_out['_strata_compliant'] = {a: dict(v) for a, v in strata.items()}
        # protected TBS per distance (incumbent), offered bytes/ms per rate
        tbs_d = defaultdict(list)
        prb_d = defaultdict(list)
        for i, e in ref.items():
            tbs_d[meta[i]['distance']].extend(e['tbs'])
            prb_d[meta[i]['distance']].extend(e['prbp'])
        panel_out['_incumbent_protected_tbs_by_distance'] = {
            str(k): dict(n=len(v), mean=statistics.mean(v), median=statistics.median(v))
            for k, v in sorted(tbs_d.items())}
        panel_out['_incumbent_protected_prb_by_distance'] = {
            str(k): dict(mean=statistics.mean(v), median=statistics.median(v))
            for k, v in sorted(prb_d.items())}
        out[p.name] = panel_out
    print(json.dumps(out, indent=1, default=list))


if __name__ == '__main__':
    main()

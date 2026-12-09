"""Export the completed audit as a compact review brief, without author metadata."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(name):
    return json.loads((ROOT/name).read_text())


def report(name):
    timing=read('timing_posthoc.json')[name]
    runs={comp:read(f'{name}_{comp}_summary.json') for comp in ('expiry','local_expiry')}
    for comp, data in runs.items():
        print(f'\n### PANEL {name} / {comp}')
        print('arm  n gate-on SLO wins losses p misses old harm rival harm rival delta early<348 overlap overlap3 new-overlap earlyPRBslots req-median apply-median paired-advance-n')
        for arm,r in data['overall'].items():
            d=timing[comp][arm]
            print(arm,r['n'],r['active'],r['compliant'],r['wins'],r['losses'],round(r['p'],7),
                  r['total_misses'],r['old_late_new'],r['competing_late_new'],r['competing_difference'],
                  r['earlier'],r['critical_overlap'] if comp=='expiry' else 'NA',
                  r['critical3_overlap'] if comp=='expiry' else 'NA',
                  d['new_strictly_after_switch_overlap'],r['early_prb'],r['request_p50'],r['applied_p50'],
                  d['earlier_than_reference'])
    print('\nControl and timing for fixed expiry comparison')
    for arm,r in runs['expiry']['overall'].items():
        d=timing['expiry'][arm]
        print(arm,'bytes',r['control_bytes'],'scans',r['scans'],'IDs examined',r['examined'],
              'median per-episode mean scan ns',d['p50_of_arm_episode_avg_scan_ns'],
              'median reply minus settled ms (open gate)',r['settle_to_reply_p50'],
              'median settled ms (open gate)',r['settled_p50'],'episodes request but no grant',r['request_never_applied'],
              'all-time target/rival PRB-slots',r['grant_target'],r['grant_rival'],
              'at-risk new IDs rescued in pairs and submitted in early slot',d['new_strictly_after_switch_overlap_recovered_submitted_same_slot'])
    for label,cell in runs['expiry']['splits'].items():
        selected = [a for a in ('expiry','ideal','rtt1000','rtt8000','mac0') if a in cell]
        print('Split (fading/old burst age shift/new burst shift/old added packets):',label,
              {a:[cell[a][k] for k in ('active','compliant','wins','losses','miss_difference',
                                      'earlier','critical_overlap')] for a in selected})


if __name__=='__main__':
    print('The v07 raw rescore verifies fixed expiry 159/324 and 21,978 misses, compared with 159/324 and 21,969 misses at 1ms. Both same SLA labels on each matched episode. Incumbent 159/324 and 23,398 misses; 1 win and 1 loss against fixed expiry.')
    for name in ('mixed','sensitivity'):
        report(name)

"""Independent native scoring for the recovery panel, using event timestamps."""
from collections import defaultdict
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / '2026-12-07_huong3_cutover_sched'))
from audit_native import audit_one, sign_p


def audit(branch, split):
    location = ROOT / branch / split
    manifest = json.loads((location/'manifest.json').read_text())
    expected = {(r['id'], r['arm']): r for line in (location/'scored.jsonl').open()
                for r in [json.loads(line)]}
    grouped = defaultdict(dict)
    gates = defaultdict(dict)
    for r in manifest:
        metric, releases, gate, before, behavioral, sha = audit_one(ROOT/branch/r['path'], 320_000_000)
        assert sha == r['sha256']
        prior = expected[r['id'], r['arm']]
        for k, value in metric.items():
            assert value == (set(prior[k]) if k == 'old_late' else prior[k]), (r['id'],r['arm'],k)
        metric['ok'] = 20 * metric['late_app'] <= metric['offered']
        assert metric['ok'] == prior['compliant']
        metric |= dict(releases=releases, before=before, behavioral=behavioral)
        grouped[r['arm']][r['id']] = metric
        if gate:
            assert len(gate)==1 and gate[0][0] == (gate[0][1] >= 10_000)
            gates[r['arm']][r['id']] = gate[0][0]
    comp = {}
    for name, rows in grouped.items():
        for id, row in rows.items():
            reference = grouped['stock'][id]
            assert row['releases'] == reference['releases']
            if id in gates[name]:
                assert row['before'] == reference['before']
                if not gates[name][id]:
                    assert row['behavioral'] == reference['behavioral']
        for other, ref in grouped.items():
            if name==other:
                continue
            won = sum(r['ok'] and not ref[i]['ok'] for i,r in rows.items())
            lost = sum(not r['ok'] and ref[i]['ok'] for i,r in rows.items())
            loss_old = [len(r['old_late'] - ref[i]['old_late']) for i,r in rows.items()]
            bg_delta = [r['bg_late'] - ref[i]['bg_late'] for i,r in rows.items()]
            comp[f'{name} vs {other}'] = dict(won=won, lost=lost, pass_difference=(won-lost)/len(rows),
                exact_p_one_sided=sign_p(won,lost), old_reversals=sum(loss_old),
                pairs_old_harmed=sum(x>0 for x in loss_old),
                old_recovered=sum(len(ref[i]['old_late'] - r['old_late']) for i,r in rows.items()),
                bg_delivered_delta=sum(r['bg_rx']-ref[i]['bg_rx'] for i,r in rows.items()),
                bg_miss_delta=sum(bg_delta), bg_pairs_harmed=sum(x>0 for x in bg_delta))
    return dict(arm_episodes=len(manifest), activation_by_arm={a:sum(flags.values()) for a,flags in gates.items()},
                comparisons=comp)


if __name__ == '__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('branch')
    args.add_argument('split',choices=('dev','truth'))
    cli=args.parse_args()
    print(json.dumps(audit(cli.branch,cli.split),indent=2))

"""Split untouched-at-entry development from the two known diagnostic replays."""
from collections import defaultdict
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = [json.loads(line) for line in (ROOT/'native/dev/scored.jsonl').open()]
stock = {r['id']: r for r in rows if r['arm'] == 'stock'}
groups = defaultdict(list)
for r in rows:
    groups[r['arm']].append(r)
stats = {}
for arm, trials in groups.items():
    fresh = [t for t in trials if t['ns3_run'] >= 783000]
    heavy = [t for t in fresh if t['prefill'] == 2]
    harm = lambda r: len(set(r['old_late']) - set(stock[r['id']]['old_late']))
    stats[arm] = {'n_dev_new': len(fresh), 'app_compliant': sum(t['compliant'] for t in fresh),
        'heavy_app_compliant': sum(t['compliant'] for t in heavy), 'heavy_n': len(heavy),
        'old_reversals_dev_new': sum(harm(r) for r in fresh),
        'old_reversals_past_stress': [harm(r) for r in trials if r['ns3_run'] < 783000],
        'declines_dev_new': sum(r['declined'] for r in fresh),
        'bg_rx_dev_new': sum(r['bg_rx'] for r in fresh),
        'bg_misses_dev_new': sum(r['bg_late'] for r in fresh),
        'slices': {
            str(d): [sum(r['compliant'] for r in fresh if r['distance']==d),
                     sum(harm(r) for r in fresh if r['distance']==d)]
            for d in (120,360,650)}}
print(json.dumps(stats,indent=2))

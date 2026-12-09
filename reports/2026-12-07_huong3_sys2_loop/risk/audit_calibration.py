"""Independent recomputation of the fixed-policy screen from saved raw events."""
from collections import Counter
import json
import math
from pathlib import Path
import sys

RISK = Path(__file__).resolve().parent
LOOP = RISK.parent
SYS2 = LOOP.parent/'2026-12-07_huong3_sys2'
sys.path.insert(0,str(SYS2/'audit'))
from native_packets import from_events, literal_fifo

nominee = json.loads((RISK/'development.json').read_text())['selected']['policy']
receipt = json.loads((RISK/'calibration.json').read_text())
cfg = json.loads((LOOP/'fresh_config.json').read_text())['cal2']
assert nominee == receipt['policy'] == {'k':3,'cutoff':9,'limit':'1/20'}
native = LOOP/'native'
records = json.loads((native/'cal2/manifest.json').read_text())
counts = Counter()
false_witnesses = []
for record in records:
    raw = from_events(native/record['path'],record['sha256'])
    assert raw['plan_matches'] and record['return_code'] == 0
    compliant = 20 * raw['misses'][12] <= raw['n']
    missed_nominal = literal_fifo(raw['plan'],raw['qtx'],[3]*68,9)
    accepted = 20 * missed_nominal <= raw['n']
    counts['episodes'] += 1
    counts['compliant'] += compliant
    counts['issued'] += accepted
    counts['correct'] += accepted and compliant
    counts['false'] += accepted and not compliant
    if accepted and not compliant:
        false_witnesses.append({k:record[k] for k in ('id','path','ns3_run','distance','rate','prefill')} |
                               {'qTX':raw['qtx'],'qIF':raw['qif'],'misses':raw['misses'][12],
                                'eligible':raw['n'],'nominal_score_numerator':missed_nominal,
                                'tail_max_ns':raw['maximum_tail_ns'],
                                'floor2_shortfalls':raw['floor2_shortfalls']})
official = receipt['metrics']['selected']
assert len(records) == len({r['ns3_run'] for r in records}) == cfg['cases']
assert all(value==official[key] for key,value in counts.items())
assert counts['false'] == 1
n = counts['issued']
p = official['conditional_risk_ub95']
assert math.isclose((1-p)**n+n*p*(1-p)**(n-1),.05,abs_tol=1e-12)
print(json.dumps(dict(checks=dict(counts),exact_screen_ub=p,false_witnesses=false_witnesses),indent=2))

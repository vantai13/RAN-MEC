"""How different are the three 'independent run indices' per coordinate?
Usage: python3 -I replicate_check.py SCORED_JSONL_OF_PANEL ARM
Uses only the panel's scored.jsonl fields offered/late/compliant/first_loan (values were
independently reproduced by rescore_receiver.py for the totals)."""
import json, sys
from collections import defaultdict
rows = [json.loads(l) for l in open(sys.argv[1])]
arm = sys.argv[2]
g = defaultdict(list)
for r in rows:
    if r['arm'] != arm:
        continue
    g[(r['distance'], r['background'], r['prefill'], r['rate'])].append((r['rep'], r['late'], r['compliant'], r.get('first_loan'), r.get('radio_open')))
same_late = same_label = n = 0
open_mixed = 0
for k, v in sorted(g.items()):
    n += 1
    lates = {x[1] for x in v}
    labels = {x[2] for x in v}
    same_late += len(lates) == 1
    same_label += len(labels) == 1
    open_mixed += len({x[4] for x in v}) > 1
print(f'{arm}: coordinates {n}; all reps identical late count {same_late}; identical compliance label {same_label}; gate-open status mixed across reps {open_mixed}')
for k, v in list(sorted(g.items()))[:12]:
    print(k, sorted(v))

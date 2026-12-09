"""Descriptive suitability check for public SMEC measurements, without cross-run pairing."""
import csv
from collections import defaultdict
import json
from pathlib import Path

folder=Path(__file__).resolve().parent
groups=defaultdict(list)
with (folder/'smec_samples.csv').open(newline='') as f:
    for row in csv.DictReader(f):
        if row['field'] in ('inference','end_to_end') and int(row['frame_id'])!=0:
            groups[row['contention_label'],row['field']].append(float(row['duration_ms']))
out={}
for key,samples in sorted(groups.items()):
    out['/'.join(key)]={'n':len(samples),'over_12ms':sum(x>12 for x in samples),
                        'over_100ms':sum(x>100 for x in samples)}
(folder/'smec_scope_check.json').write_text(json.dumps(out,indent=2)+'\n')
for key,d in out.items():
    print(key,d)

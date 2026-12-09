import csv
import importlib.util
import json
import sys
from dataclasses import replace
from pathlib import Path
from random import Random

model = Path(sys.argv[1]).resolve()
module_file = model / 'screen' / 'screen.py'
sys.path.insert(0, str(module_file.parent))
spec = importlib.util.spec_from_file_location('m10_screen', module_file)
screen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(screen)
from p3m.traffic import protected_deliveries, protected_source

manifest = model / 'screen' / 'production_manifest_6.jsonl'
params = [
    record for record in map(json.loads, manifest.open())
    if record['job']['generator'] == 'G3' and record['job']['clock'] == 'release'
    and record['job']['load'] == 0.9 and record['job']['competitors'] == 4
]
assert len(params) == 6
columns = ['regime', 'configured_break_ms', 'applied_break_ms', 'seed', 'window_ms',
           'offered_frames', 'source_omitted', 'ingress_after_or_at_release_budget',
           'ingress_with_slack']
rows = []
for record in params:
    job = record['job']
    scenario = screen.scenario(job)
    slot = scenario.radio.slot_ms
    cfg = scenario.traffic
    for seed in record['seeds']:
        source = protected_source(cfg, slot, Random(seed))
        for break_slots in (cfg.downtime, 0):
            traffic = replace(cfg, downtime=break_slots)
            ingress = {}
            for index, release, arrival, _, _ in protected_deliveries(traffic, source, slot):
                frame = source[index][2]
                previous = ingress.setdefault(frame, (release, []))
                assert previous[0] == release
                previous[1].append(arrival)
            for window in (100, 200):
                cohort = [(release, arrivals) for release, arrivals in ingress.values()
                          if cfg.cutover <= release <= cfg.cutover + round(window / slot)]
                omitted = 0
                late = 0
                eligible = 0
                for release, arrivals in cohort:
                    if any(a is None for a in arrivals):
                        omitted += 1
                    elif max(arrivals) >= release + cfg.deadline:
                        late += 1
                    else:
                        eligible += 1
                rows.append([job['regime'], job['parameters']['g3_break_ms'], break_slots * slot,
                             seed, window, len(cohort), omitted, late, eligible])
assert len(rows) == 144
assert all(sum(row[-3:]) == row[-4] for row in rows)
with Path(sys.argv[2]).open('w', newline='') as stream:
    output = csv.writer(stream)
    output.writerow(columns)
    output.writerows(rows)
print(f'PASS {len(rows)} regime/break/seed/window rows and complete accounting')
for w in (100, 200):
    for cfg_break, applied in [(7, 7), (7, 0), (159, 159), (159, 0)]:
        subset = [r for r in rows if r[4] == w and r[1:3] == [cfg_break, applied]]
        assert len(subset) == 18
        counts = [sum(r[i] for r in subset) for i in range(5, 9)]
        print(w, cfg_break, applied, *counts)

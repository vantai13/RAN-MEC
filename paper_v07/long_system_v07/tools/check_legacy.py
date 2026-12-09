"""Verify prior experimental facts retained in the system manuscript."""
import argparse
import json
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('reports',type=Path)
a=p.parse_args()
root=a.reports

def load(s,p):
    return json.loads((root/s/p).read_text())

route=load('2026-12-08_huong3_closed_loop','dev_comparison.json')
assert route['headroom']['opportunity_gains']==0 and route['headroom']['constant_decisions']==54
assert route['overall']['radio3_now']['compliant']==31
assert route['overall']['radio3_now']['late']-route['overall']['radio3_fixed8']['late']==4
legacy=load('2026-12-07_huong3_cutover_sched','native/dev_results.json')
assert legacy['prefill2']['burst10']['compliant']==0
assert legacy['prefill2']['burst10']['compliant_rlc']==15 and legacy['prefill2']['burst10']['n']==18
shared=load('2026-12-07_huong3_cutover_sched','shared/truth_results.json')
assert shared['all']['spare_burst7']['old_new_late']==8 and shared['all']['spare_burst7']['n']==180
eva=load('2026-12-08_huong3_closed_loop','late_eva_summary.json')
b=eva['summary']['overall']
assert b['radio3_now']['compliant']==49 and b['queue_g3_b44_t332_fit']['compliant']==56
assert b['queue_g3_b44_t332_fit']['pairs']['radio3_now']['old_336_reversal']==17
print('Legacy system, queue-clock, and harm counts match.')

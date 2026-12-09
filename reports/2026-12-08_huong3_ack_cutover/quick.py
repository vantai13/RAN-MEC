"""Readable development comparison without re-opening each raw CSV."""
import argparse
from pathlib import Path
from statistics import median
from collections import Counter
import boost_study
from study import compare, ROOT

p=argparse.ArgumentParser()
p.add_argument('panels',nargs='+')
for panel in p.parse_args().panels:
    rows=compare.load(panel)
    base=rows['radio3_now']
    expiry=rows.get('fixed348',base)
    print(panel,len(base))
    for name,trials in rows.items():
        n=len(trials)
        assert base.keys()==trials.keys()
        starts=[r['first_loan'] for r in trials.values() if r['first_loan'] is not None]
        print(name,
              sum(r['compliant'] for r in trials.values()),
              sum(r['late'] for r in trials.values()),
              sum(r['bg_late']-base[i]['bg_late'] for i,r in trials.items()),
              sum(len(set(r['old_336'])-set(base[i]['old_336'])) for i,r in trials.items()),
              sum(r['compliant'] and not expiry[i]['compliant'] for i,r in trials.items()),
              len(starts), median(starts) if starts else '-')

"""Display delay, compliance, selected tail outcomes and joint differences."""
from collections import Counter
import json
import sys
from compare import load, compare, headroom

for name in sys.argv[1:]:
    rows=load(name)
    all_scores=compare(rows)
    print(name)
    print("headroom", {k:v for k,v in headroom(rows).items() if k!='earliest_wait_ms'})
    for arm,r in all_scores.items():
        old=r['pairs'].get('radio3_now',{})
        x=rows[arm]
        approved=sum(z['compliant'] and not z['forced'] for z in x.values())
        wrong=sum(not z['compliant'] and not z['forced'] for z in x.values())
        by_rate=Counter(y['rate'] for y in x.values() if y['compliant'])
        print(arm,r['compliant'],r['n'],round(r['wait_mean_ms'],3),'forced',r['forced'],
              'voluntary (safe/unsafe)',approved,wrong,'late',r['late'],'old336',old.get('old_336_reversal'),
              'app_pair',[old.get('gained'),old.get('lost')], sorted(by_rate.items()))

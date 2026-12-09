"""Locate cases in which the retrospective cumulative bounds add coverage."""
import json
import math
from run import OLD, PANELS, KS, TAILS, BUDGETS, requirement, run_decision, states, read_native


def at(panel):
    native = OLD / 'native'
    historical = OLD / 'frontier' / 'eval01' / f'{panel}_decisions.jsonl'
    old = {}
    with historical.open() as file:
        for line in file:
            r = json.loads(line)
            if r['deadline'] == 12 and r['arm'] == 'retrospective_valid_lattice':
                old[r['id']] = r['approve'] and r['compliant'] is True
    contenders = [('H', k, length, b) for k in KS for length in TAILS for b in BUDGETS]
    contenders += [('B', k, length, 0) for k in KS for length in TAILS]
    records = []
    for row in read_native(native,native/panel/'manifest.json',460):
        st = states(row)
        if st['truth'][0] is not True:
            continue
        found = []
        for key in contenders:
            q = requirement(st,key)
            if math.isfinite(q) and run_decision(st,key,q)[0]:
                found.append({'arm':key,'score':q})
        records.append({'id':row['id'],'rate':row['rate'],'distance':row['distance'],
                        'qTX':row['q_tx'],'old':old[row['id']],'new':bool(found),'witnesses':found})
    return {
        'compliant': len(records),'old':sum(r['old'] for r in records),
        'cumulative_any':sum(r['new'] for r in records),
        'gain':[r for r in records if r['new'] and not r['old']],
        'loss':[r for r in records if r['old'] and not r['new']],
    }


if __name__ == '__main__':
    print(json.dumps({p:at(p) for p in PANELS if p != 'cal'},indent=2))

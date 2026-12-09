"""Explore one causal DCI guard jointly with a cumulative service contract."""
from collections import Counter
import csv
from itertools import product
import json
import math
from run import OLD, KS, TAILS, BUDGETS, read_native, states, requirement, run_decision, count

PANELS = ('cal', 'heldout')
MS = 1_000_000
MENU = {'mcs_p10': (8,12,16,20,24,26,28),
        'mcs_median': (8,12,16,20,24,26,28), 'tbs_p10': (1080,1350,1620,1890,2160)}


def features(path):
    mcs, tbs, times = [], [], set()
    with path.open(newline='') as handle:
        for row in csv.DictReader(handle):
            t = int(row['t_ns'])
            if t >= 320 * MS:
                break
            if 280 * MS <= t and row['kind']=='dci_new' and row['site']=='0':
                mcs.append(int(row['seq']))
                tbs.append(int(row['bytes']))
                times.add(t)
    if len(times) < 20:
        return {k:None for k in MENU}
    lo = math.ceil(.1 * len(mcs))-1
    middle = math.ceil(.5 * len(mcs))-1
    return {'mcs_p10':sorted(mcs)[lo], 'mcs_median':sorted(mcs)[middle], 'tbs_p10':sorted(tbs)[lo]}


def in_scope(row, guard):
    x = row['features'][guard[0]]
    return x is not None and x >= guard[1]


def baseline(row, k):
    base = row['baseline'][k]
    return base['approve'],base['valid'],row['truth'][0],base['bound']


def evaluate(panel, guard, key, q):
    cumulative = []
    static = []
    scope_compliant = 0
    scope_noncompliant = 0
    distances = Counter()
    for row in panel:
        if in_scope(row, guard):
            cumulative.append(run_decision(row, key, q))
            static.append(baseline(row,key[1]))
            scope_compliant += row['truth'][0] is True
            scope_noncompliant += row['truth'][0] is False
            distances[row['distance']] += 1
        else:
            excluded = False,None,row['truth'][0],None
            cumulative.append(excluded)
            static.append(excluded)
    return {**count(cumulative),'scope_compliant':scope_compliant,'scope_noncompliant':scope_noncompliant,
            'scope_distances':distances,'static_same_guard':count(static)}


def fulfilled(r):
    return (r['issued'] >= 24 and r['scope_compliant'] and r['scope_noncompliant'] and
            r['invalid']*20 <= r['issued'] and 4*r['correct'] >= r['compliant'] and not r['false_under_valid'])


def main():
    native = OLD/'native'
    panels = {p: [states(row) | {'features':features(native/row['path']),'distance':row['distance']}
                  for row in read_native(native,native/p/'manifest.json',460)] for p in PANELS}
    keys = [('H', k, L, J) for k,L,J in product(KS,TAILS,BUDGETS)]
    keys += [('B', k, L, 0) for k,L in product(KS,TAILS)]
    trials = []
    for feature, thresholds in MENU.items():
        for threshold in thresholds:
            guard = (feature,threshold)
            dev = [r for r in panels['cal'] if in_scope(r,guard)]
            n = len(dev)
            if n < 24:
                continue
            rank = math.ceil(.95*(n+1))
            for key in keys:
                scores = sorted(requirement(r,key) for r in dev)
                q = scores[rank-1] if rank <= n else math.inf
                q = int(q) if math.isfinite(q) else None
                trials.append({'guard':guard,'key':key,'cal_n':n,'q':q,
                               'finite':sum(math.isfinite(z) for z in scores),
                               'cal':evaluate(panels['cal'],guard,key,q)})
    winners = [t for t in trials if fulfilled(t['cal'])]
    order = lambda t: (t['cal']['correct_with_valid'],t['cal']['issued'],-t['cal']['invalid'])
    selected = max(winners,key=order,default=None)
    positive = max((t for t in winners if t['q'] is not None and t['q']>0),key=order,default=None)
    static_alts = [t for t in trials if fulfilled(t['cal']['static_same_guard'] | {
        'scope_compliant':t['cal']['scope_compliant'],'scope_noncompliant':t['cal']['scope_noncompliant']})]
    best_static = max(static_alts,key=lambda t: (
        t['cal']['static_same_guard']['correct_with_valid'],t['cal']['static_same_guard']['issued'],
        -t['cal']['static_same_guard']['invalid']),default=None)
    for t in (selected,positive,best_static):
        if t is not None:
            t['heldout'] = evaluate(panels['heldout'],t['guard'],t['key'],t['q'])
    return {'trials':len(trials),'cal_pass':len(winners),
            'cal_pass_positive':sum(t['q']>0 for t in winners),
            'winner':selected,'winner_positive':positive,'winner_static':best_static,
            'max_other_useful':max(trials,key=order,default=None),
            'feature_presence':{p:{k: sum(r['features'][k] is not None for r in panel)
                                       for k in MENU} for p,panel in panels.items()},
            'all_trials':trials}


if __name__=='__main__':
    print(json.dumps(main(),indent=2))

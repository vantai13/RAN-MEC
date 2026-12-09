"""Replay SYS2 from saved native packet metadata for FIFO progress contracts."""
from collections import Counter
from itertools import accumulate, product
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / '2026-12-07_huong3_sys2'
sys.path.insert(0, str(OLD / 'frontier'))
from events import NS, OPPORTUNITIES, read_native
from evaluate import assess, outcome

D = 12
LENGTH = len(OPPORTUNITIES)
KS = (2, 3)
TAILS = (3, 5, 8, 10, 11)
BUDGETS = (0, 1, 2, 3, 5)
PANELS = ('cal', 'heldout', 'shift')


def progress(arrivals, q, capacities):
    done = [0]
    for j, cap in enumerate(capacities):
        if j < len(arrivals):
            q += arrivals[j]
        sent = min(q, cap)
        q -= sent
        done.append(done[-1] + sent)
    return done


def ranks(arrivals, q, ta):
    cumulative = list(accumulate(arrivals, initial=q))
    return [(j + D - ta, cumulative[j + 1], n) for j, n in enumerate(arrivals) if n]


def miss_bound(points, lower):
    return sum(min(n, max(0, r - lower[t])) for t, r, n in points)


def required_lag(ref, actual, points):
    maxlag = 0
    for t, _, _ in points:
        i = t - maxlag
        while i > 0 and ref[i] > actual[t]:
            i -= 1
        maxlag = max(maxlag, t - i)
    return maxlag


def required_deficit(ref, actual, points):
    return max((max(0, ref[t] - actual[t]) for t, _, _ in points), default=0)


def tail_count(row, length):
    late = 0
    for ingress, sent, done in row['outcome_pairs']:
        if sent is None or sent > (ingress // NS + D - length) * NS:
            continue
        due = sent + length * NS
        if done is None and row['capture_ns'] < due:
            return None
        late += done is None or done > due
    return late


def states(row):
    plan = row['plan']
    N = sum(plan)
    q = row['q_tx']
    actual = list(accumulate(row['stage1_submitted'], initial=0))
    base_ok = not row['issues'] and row['arrival_verified']
    row_states = {}
    for k in KS:
        ref = progress(plan, q, [k] * LENGTH)
        for length in TAILS:
            points = ranks(plan, q, length)
            tail = tail_count(row, length)
            lag = required_lag(ref, actual, points)
            debt = required_deficit(ref, actual, points)
            bounds_b = [miss_bound(points, [max(0, x-b) for x in ref]) for b in range(debt + 1)]
            bounds_l = [miss_bound(points, [ref[max(0, t-h)] for t in range(LENGTH + 1)]) for h in range(lag + 1)]
            row_states[k, length] = (ref, points, debt, lag, tail, min(bounds_b), min(bounds_l))
    return {'n': N, 'ok': base_ok, 'truth': outcome(row, D), 'states': row_states,
            'baseline': {k: assess(row, D, (k, 3)) for k in KS}}


def requirement(st, key):
    kind, k, length, budget = key
    _, _, debt, lag, tail, _, _ = st['states'][k, length]
    if not st['ok'] or tail is None or 100 * tail > st['n'] * budget:
        return math.inf
    return debt if kind == 'B' else lag


def run_decision(st, key, chosen):
    kind, k, length, budget = key
    ref, points, _, _, _, _, _ = st['states'][k, length]
    if chosen is None:
        return False, None, st['truth'][0], None
    if kind == 'B':
        lower = [max(0, x - chosen) for x in ref]
    else:
        lower = [ref[max(0, t - chosen)] for t in range(LENGTH + 1)]
    bound = miss_bound(points, lower) + st['n'] * budget // 100
    valid = requirement(st, key) <= chosen
    approve = 20 * bound <= st['n']
    if valid:
        assert st['truth'][1] <= bound
    return approve, valid, st['truth'][0], min(bound, st['n'])


def count(rows):
    return {
        'n': len(rows),
        'compliant': sum(s is True for _, _, s, _ in rows),
        'noncompliant': sum(s is False for _, _, s, _ in rows),
        'issued': sum(v is not None for _, v, _, _ in rows),
        'invalid': sum(v is False for _, v, _, _ in rows),
        'correct': sum(a and s is True for a, _, s, _ in rows),
        'false': sum(a and s is False for a, _, s, _ in rows),
        'false_under_valid': sum(a and v is True and s is False for a, v, s, _ in rows),
        'correct_with_valid': sum(a and v is True and s is True for a, v, s, _ in rows),
    }


def toys():
    cases = 0
    for arrivals, q, ref_rate, slots in product(
        product(range(3), repeat=4), range(3), (1, 2), product(range(3), repeat=4)
    ):
        ref = progress(arrivals, q, [ref_rate] * 12)
        actual = progress(arrivals, q, [*slots, *([1] * 8)])
        ranks_by_t = ranks(arrivals, q, 10)
        actual_miss = miss_bound(ranks_by_t, actual)
        b = required_deficit(ref, actual, ranks_by_t)
        h = required_lag(ref, actual, ranks_by_t)
        bound_b = miss_bound(ranks_by_t, [max(0, x - b) for x in ref])
        bound_h = miss_bound(ranks_by_t, [ref[max(0, t-h)] for t in range(len(ref))])
        assert actual_miss <= bound_b and actual_miss <= bound_h
        if b:
            assert any(ref[t] - (b-1) > actual[t] for t, _, _ in ranks_by_t)
        if h:
            assert any(ref[max(0, t-(h-1))] > actual[t] for t, _, _ in ranks_by_t)
        cases += 1
    return cases


def main():
    native = OLD / 'native'
    panels = {p: [states(r) for r in read_native(native, native/p/'manifest.json', 460)] for p in PANELS}
    n = len(panels['cal'])
    rank = math.ceil(.95 * (n + 1))
    cases = {}
    for kind, k, length, budget in product(('B','H'), KS, TAILS, BUDGETS):
        if kind == 'B' and budget:
            continue
        key = (kind, k, length, budget)
        cal = [requirement(st, key) for st in panels['cal']]
        q = sorted(cal)[rank - 1]
        chosen = int(q) if math.isfinite(q) else None
        cases[':'.join(map(str,key))] = {
            'cal_finite': sum(math.isfinite(x) for x in cal),
            'chosen': chosen,
            **{p: count([run_decision(r,key,chosen) for r in panel]) for p,panel in panels.items()},
            'oracle': {p: count([run_decision(r,key,int(req) if math.isfinite(req) else None)
                                  for r in pa if (req := requirement(r,key)) >= 0]) for p,pa in panels.items()}
        }
    return {'toy_cases': toys(), 'rank': rank,
            'static': {str(k): {p: count([(r['baseline'][k]['approve'],r['baseline'][k]['valid'],
                                          r['truth'][0],r['baseline'][k]['bound']) for r in panel])
                               for p, panel in panels.items()} for k in KS}, 'cases': cases}


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))

"""Exploratory horizon and prefix-only guard checks proposed in the Claude review."""
from collections import Counter
import csv
from fractions import Fraction
import json
import math
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(BASE/'frontier'),str(BASE/'audit')]
from events import read_native
from evaluate import assess

MS = 1_000_000
ASSUME = (3,3)
DELAYS = (3,5,8,10,11)
FEATURES = ('q_tx', 'q_if', 'prior_retx_prb_share')


def dci_prefix(record):
    amounts = Counter()
    with (BASE/'native'/record['path']).open() as stream:
        for line in csv.DictReader(stream):
            kind = line['kind']
            if kind in ('prb_new','prb_retx') and int(line['site']) == 0 and 280*MS <= int(line['t_ns']) < 320*MS:
                amounts[kind] += int(line['bytes'])
    n = amounts.total()
    return Fraction(amounts['prb_retx'],n) if n else None


def full_and_cutoff(rows):
    out = {str(lag): {'full_no_floor': 0, 'scoped_no_floor':0,
                       'full_joint_valid': 0, 'scoped_joint_valid': 0,
                       'full_tail_required_ms': Counter(),'scoped_tail_required_ms': Counter()}
           for lag in DELAYS}
    for row in rows:
        fifo_short = [submitted < min(1,ready) for submitted,ready
                      in zip(row['stage1_submitted'],row['stage1_ready'],strict=True)]
        assert row['arrival_verified'] and not row['issues']
        last = max(i for i,n in enumerate(row['plan']) if n)
        for lag in DELAYS:
            stats = out[str(lag)]
            n = last + (12-lag)
            left = any(fifo_short)
            right = any(fifo_short[:n])
            tails = row['tail_pairs']
            scoped = [pair for pair in tails if pair[0] <= 320*MS]
            scoped.extend((s,r) for t,s,r in row['outcome_pairs']
                          if s is not None and s <= (t//MS + 12-lag)*MS)
            actual = lambda pairs: (max((math.ceil((r-s)/MS) for s,r in pairs if r is not None),default=0)
                                    if all(r is not None for s,r in pairs) else 'unverified')
            tail = actual(tails)
            tail_scoped = actual(scoped)
            stats['full_no_floor'] += left
            stats['scoped_no_floor'] += right
            stats['full_joint_valid'] += not left and isinstance(tail,int) and tail <= lag
            stats['scoped_joint_valid'] += not right and isinstance(tail_scoped,int) and tail_scoped <= lag
            stats['full_tail_required_ms'][tail] += 1
            stats['scoped_tail_required_ms'][tail_scoped] += 1
    return out


def load(panel):
    native = BASE/'native'
    return list(read_native(native,native/panel/'manifest.json',460))


def attach(rows):
    return [(row|{'prior_retx_prb_share':dci_prefix(row)},assess(row,12,ASSUME)) for row in rows]


def select_rule(cal,feature):
    values = sorted({row[feature] for row,_ in cal if row[feature] is not None})
    rules = [('le',value) for value in values] + [('ge',value) for value in reversed(values)]
    best = ('none',None)
    most = 0
    for rule in rules:
        issued = [decision for row,decision in cal if includes(row[feature],rule)]
        if len(issued) >= 24 and len(issued) > most and 20*sum(not rec['valid'] for rec in issued) <= len(issued):
            best,most = rule,len(issued)
    return best


def includes(feature,rule):
    direction,value = rule
    return feature is not None and (direction == 'le' and feature <= value or
                                    direction == 'ge' and feature >= value)


def grade(rows,feature,rule):
    kept = [(row,decision) for row,decision in rows if includes(row[feature],rule)]
    return {'episodes': len(rows), 'issued': len(kept),
            'invalid_issued': sum(not d['valid'] for _,d in kept),
            'compliant':sum(d['compliant'] is True for _,d in rows),
            'approve_correct':sum(d['approve'] and d['compliant'] is True for _,d in kept),
            'approve_incorrect':sum(d['approve'] and d['compliant'] is False for _,d in kept),
            'approve_invalid':sum(d['approve'] and not d['valid'] for _,d in kept),
            'floor_zero_retained':sum(any(s < min(1,q) for q,s in
                zip(r['stage1_ready'],r['stage1_submitted'],strict=True)) for r,_ in kept)}


if __name__ == '__main__':
    panels = {split: load(split) for split in ('cal','heldout','shift')}
    attached = {split: attach(rows) for split,rows in panels.items()}
    results = {}
    for feature in FEATURES:
        rule = select_rule(attached['cal'],feature)
        results[feature] = {'rule':[rule[0],str(rule[1])],
                            **{split:grade(rows,feature,rule) for split,rows in attached.items()}}
    print(json.dumps({'cutoff': {split:full_and_cutoff(rows) for split,rows in panels.items()},
                      'prefix_guards': results},indent=2))

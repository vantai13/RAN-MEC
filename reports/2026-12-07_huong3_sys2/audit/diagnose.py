"""Exploration on exposed SYS2 traces; no new fit, contract issuance, or truth run."""
from collections import Counter, defaultdict
import json
from pathlib import Path
from native_packets import event_replay, literal_fifo
from replay import inspect

ROOT = Path(__file__).resolve().parents[1]
MS = 1_000_000
D = 12


def exact(row, raw, profiles):
    ingress, tx, rx, dropped, *_ = raw
    cohort = {seq: t for seq,(t,_) in ingress.items() if 320*MS <= t < 368*MS}
    in_flight = row['initial_qif']
    options = {}
    for k_type,k in profiles:
        for lag in (3,5,8,10,11):
            window = D-lag
            active = [i for i,v in enumerate(row['plan']) if v]
            n_slots = active[-1]+window
            schedule = row['service_observed'] if k_type == 'replay' else [k]*68
            guaranteed = row['misses'][D]
            bound = literal_fifo(row['plan'],row['qtx'],schedule,window)
            assert guaranteed <= len(cohort)
            proof_tail_ids = set(in_flight)
            proof_tail_ids.update(s for s,t in cohort.items()
                                  if tx.get(s,float('inf')) <= (t//MS+window)*MS)
            scoped_tail_valid = all(rx.get(s,float('inf')) <= tx[s]+lag*MS for s in proof_tail_ids)
            stage_failures = row['stage1_drops'] or any(
                observed < min(required,q) for required,q,observed in
                zip(schedule[:n_slots],row['backlogs'][:n_slots],row['service_observed'][:n_slots],strict=True))
            floor_full = k_type == 'replay' or row['min_whole_supported'] >= k
            classic = floor_full and row['maximum_tail_ns'] <= lag*MS and not row['stage1_drops']
            scoped = scoped_tail_valid and not stage_failures
            if classic:
                assert scoped
            if scoped:
                cutoff_misses = sum(tx.get(s,float('inf')) > (t//MS+window)*MS for s,t in cohort.items())
                assert guaranteed <= cutoff_misses <= bound, (guaranteed,cutoff_misses,bound)
            floor_relief = not floor_full and not stage_failures
            tail_relief = scoped_tail_valid and row['maximum_tail_ns'] > lag*MS
            options[k_type,k,lag] = (classic,scoped,20*bound<=len(cohort),floor_relief,tail_relief)
    return options


def summarize(panel):
    records = json.loads((ROOT/'native'/panel/'manifest.json').read_text())
    packet_audits = inspect(panel)
    matrix = defaultdict(Counter)
    cases = defaultdict(Counter)
    counts = Counter()
    for r in records:
        row = packet_audits[r['id']]
        raw = event_replay(ROOT/'native'/r['path'],r['sha256'])
        counts['episodes'] += 1
        counts['compliant'] += row['compliant'][D]
        for key in ('all',f'distance_{r["distance"]}',f'rate_{r["rate"]}',f'prefill_{r["prefill"]}',
                    f'competing_{r["background"]}'):
            c = cases[key]
            c['episodes'] += 1
            c['zero_floor'] += row['min_whole_supported'] == 0
            c['tail_gt_3ms'] += row['maximum_tail_ns'] > 3*MS
            c['both'] += row['min_whole_supported'] == 0 and row['maximum_tail_ns'] > 3*MS
        opts = exact(row,raw,(('constant',k) for k in (1,2,3)))
        opts.update(exact(row,raw,(('replay',0),)))
        for (spec,k,lag), (classic,scoped,approve,floor_relief,tail_relief) in opts.items():
            entries = [matrix[f'{spec}:{k}:L{lag}']]
            key = (spec,k,lag)
            if key == ('constant',2,3):
                for distance in (r['distance'],):
                    entries.append(matrix[f'{spec}:{k}:L{lag}:distance_{distance}'])
            for c in entries:
                c['episodes'] += 1
                c['full_valid'] += classic
                c['scoped_valid'] += scoped
                c['full_valid_approvals'] += classic and approve
                c['scoped_valid_approvals'] += scoped and approve
                c['floor_relief'] += floor_relief
                c['tail_relief'] += tail_relief
        for spec in ('constant','replay'):
            for idx,label in ((0,'full'),(1,'scoped')):
                counts[f'{spec}_any_{label}_valid_approval'] += any(
                    value[idx] and value[2] for key,value in opts.items() if key[0] == spec)
    return {'totals':dict(counts),'strata':dict(cases),'by_spec':dict(matrix)}


print(json.dumps({panel:summarize(panel) for panel in ('cal','heldout','shift')},indent=2))

"""Read-only independent audit of completed v07/SYS4 CSV and scoring artifacts."""

import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
MS = 1_000_000
DEADLINE = 12 * MS
EARLY = 348 * MS


@dataclass
class Episode:
    target: dict = field(default_factory=dict)
    competing: dict = field(default_factory=dict)
    target_rx: dict = field(default_factory=dict)
    competing_rx: dict = field(default_factory=dict)
    grants: dict = field(default_factory=dict)
    gate: bool = False
    switch: int | None = None
    burst_first: int | None = None
    first_request: int | None = None
    cohort: set = field(default_factory=set)
    missed: set = field(default_factory=set)
    old_missed: set = field(default_factory=set)
    old_admitted_missed: set = field(default_factory=set)
    rival_missed: set = field(default_factory=set)
    declined: set = field(default_factory=set)

    @property
    def compliant(self):
        return 20 * len(self.missed) <= len(self.cohort)


def read_episode(row, directory):
    path = directory / row['path']
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == row['sha256'], path
    result = Episode()
    transfer = defaultdict(dict)
    transfer_index = {}
    reassembly_index = {}
    dci = defaultdict(dict)
    occupied = defaultdict(int)
    requested = {}
    shape = {}
    for index, line in enumerate(raw.splitlines()[1:]):
        kind, *payload = line.split(b',')
        if kind not in {b'tx', b'decline', b'bg_tx', b'reassemble', b'bg_rx',
                        b'loan', b'gate', b'plan', b'switch', b'applied', b'prb_new', b'prb_retx'}:
            continue
        t, i, role, rnti, size = map(int, payload)
        if kind in (b'tx', b'decline'):
            assert i not in result.target
            result.target[i] = t, role, kind == b'decline'
        elif kind == b'bg_tx':
            assert i not in result.competing
            result.competing[i] = t
        elif kind in (b'reassemble', b'bg_rx'):
            receive = result.target_rx if kind == b'reassemble' else result.competing_rx
            assert i not in receive
            receive[i] = t
            if kind == b'reassemble':
                reassembly_index[i] = (t, index)
        elif kind == b'gate':
            result.gate = bool(i)
        elif kind == b'switch':
            assert result.switch is None
            result.switch = t
        elif kind == b'plan':
            shape[i] = size
        elif kind == b'loan' and role:
            assert i not in requested
            requested[i] = t
        elif kind == b'applied':
            assert role not in transfer[t]
            transfer[t][role] = i, rnti, size
            transfer_index.setdefault(t, index)
        elif kind in (b'prb_new', b'prb_retx'):
            occupied[t // MS] += size
            if kind == b'prb_new':
                dci[t][role, rnti] = size

    assert result.switch == 336 * MS + 100, path
    assert max(occupied.values(), default=0) <= 50, path
    cohort = {i: t for i, (t, _, _) in result.target.items() if 320 * MS <= t < 368 * MS}
    assert len(cohort) == sum(shape.values()), path
    burst = sorted(k for k, v in shape.items() if v > row['rate'])
    assert set(shape) == set(range(320, 368)), path
    assert len(burst) == 8 and burst == list(range(burst[0], burst[-1] + 1)), path
    assert all(v - row['rate'] == (3 if k in burst else 0) for k, v in shape.items()), path
    assert 334 + row.get('shift', 0) <= burst[0] <= 337 + row.get('shift', 0), path
    result.burst_first = burst[0]
    prefill_slot = ({0: 319, 1: 317, 2: 319}[row['prefill']]) - row.get('older', 0)
    prefill_packets = {0: 0, 1: 8, 2: row.get('volume', 32)}[row['prefill']]
    assert sum(t // MS == prefill_slot for t, _, _ in result.target.values()) == prefill_packets + 1, path
    result.cohort = set(cohort)
    result.declined = {i for i, (_, _, refused) in result.target.items() if refused}
    assert not result.declined & result.target_rx.keys(), path

    def late(i, t, receive):
        return i not in receive or receive[i] - t > DEADLINE

    result.missed = {i for i, t in cohort.items() if late(i, t, result.target_rx)}
    result.old_missed = {i for i, (t, _, _) in result.target.items()
                         if t < result.switch and late(i, t, result.target_rx)}
    result.old_admitted_missed = result.old_missed - result.declined
    result.rival_missed = {i for i, t in result.competing.items()
                           if 320 * MS <= t < 388 * MS and late(i, t, result.competing_rx)}
    result.first_request = min(requested.values(), default=None)
    for t, readers in transfer.items():
        assert readers.keys() == {0, 1}, path
        (groups, target, target_prbs), (rival_groups, rival, rival_prbs) = (readers[k] for k in (0, 1))
        assert 1 <= groups == rival_groups <= 4, path
        assert target != rival, path
        assert requested[t // MS] < t and result.gate, path
        assert dci[t][0, target] - target_prbs in (0, 2), path
        assert dci[t][1, rival] == rival_prbs, path
        if row['arm'] in ('ideal', 'lost', 'local_expiry') or row['arm'].startswith('rtt'):
            action = t, transfer_index[t]
            unsettled = [i for i, (u, _, refused) in result.target.items()
                         if u < result.switch and not refused and t <= u + DEADLINE
                         and reassembly_index.get(i, action) >= action]
            assert not unsettled, (path, t, unsettled)
        result.grants[t] = groups
    return result


def read_verified_json(path):
    raw = path.read_bytes()
    expected = path.with_suffix('.sha256').read_text().split()[0]
    assert sha256(raw).hexdigest() == expected, path
    return json.loads(raw)


def audit_panel(directory, compare_exports):
    rows = read_verified_json(directory/'manifest.json')
    legacy = directory.name in ('truth_epa', 'truth_eva')
    ref_arm = 'radio3_now' if legacy else 'incumbent'
    comparators = ('expiry_g4',) if legacy else ('expiry', 'local_expiry')
    arms_by_id = defaultdict(dict)
    design_by_id = {}
    burst_by_run = {}
    metric_rows = {}
    if compare_exports:
        suffix = 'v07_rescore' if legacy else 'metrics'
        metrics = json.loads((ROOT/f'{directory.name}_{suffix}.json').read_text())
        metric_rows = {(row['id'], row['arm']): row for row in metrics}
        assert len(metric_rows) == len(metrics) == len(rows)

    for row in rows:
        case, arm = row['id'], row['arm']
        design = tuple(row.get(k) for k in ('run', 'channel', 'prefill', 'background',
                                            'distance', 'rate', 'older', 'shift', 'volume'))
        assert design_by_id.setdefault(case, design) == design
        result = read_episode(row, directory)
        phase = result.burst_first - row.get('shift', 0)
        assert burst_by_run.setdefault((row['channel'], row['run']), phase) == phase
        assert arm not in arms_by_id[case]
        arms_by_id[case][arm] = result
        if compare_exports:
            metric = metric_rows[case, arm]
            assert metric['offered'] == len(result.cohort) and metric['success'] == result.compliant
            assert result.missed == set(metric['late'])
            assert result.old_missed == set(metric['old']) and result.rival_missed == set(metric['competitor'])
            assert result.declined == set(metric['declines'])
            assert result.grants == {t: g for t, g, _ in metric['applied']}, (case, arm)
            assert result.first_request == metric['request']
            assert result.gate == metric['gate']

    arms = set(next(iter(arms_by_id.values())))
    if directory.name == 'mixed':
        assert len(arms_by_id) == 108 and len(arms) == 13
    if directory.name == 'sensitivity':
        assert len(arms_by_id) == 324 and len(arms) == 7
        settings = defaultdict(set)
        for run, channel, prefill, bg, distance, rate, older, shift, volume in design_by_id.values():
            assert prefill == 2
            settings[(channel, older, shift, volume)].add((run, bg, distance, rate))
        assert len(settings) == 18 and all(len(v) == 18 for v in settings.values())
    groups = {}
    witnesses = {}
    for comparator in comparators:
        compare = defaultdict(lambda: defaultdict(int))
        flips = defaultdict(list)
        if comparator not in arms:
            continue
        for case, matched in arms_by_id.items():
            assert matched.keys() == arms, directory
            incumbent = matched[ref_arm]
            baseline = matched[comparator]
            for arm, episode in matched.items():
                assert episode.target == baseline.target and episode.competing == baseline.competing
                assert episode.gate == baseline.gate
                outcome_diff = int(episode.compliant) - int(baseline.compliant)
                out = compare[arm]
                out['n'] += 1
                out['active'] += episode.gate
                out['compliant'] += episode.compliant
                out['wins'] += outcome_diff > 0
                out['losses'] += outcome_diff < 0
                out['active_wins'] += (outcome_diff > 0) and episode.gate
                out['active_losses'] += (outcome_diff < 0) and episode.gate
                out['total_misses'] += len(episode.missed)
                out['miss_difference'] += len(episode.missed) - len(baseline.missed)
                out['miss_ids_new_vs_expiry'] += len(episode.missed - baseline.missed)
                out['miss_ids_recovered_vs_expiry'] += len(baseline.missed - episode.missed)
                out['old_late_new'] += len(episode.old_admitted_missed - incumbent.old_admitted_missed)
                out['old_late_recovered'] += len(incumbent.old_admitted_missed - episode.old_admitted_missed)
                out['competing_late_new'] += len(episode.rival_missed - incumbent.rival_missed)
                out['competing_late_recovered'] += len(incumbent.rival_missed - episode.rival_missed)
                out['competing_difference'] += len(episode.rival_missed) - len(baseline.rival_missed)
                out['earlier'] += any(t < EARLY for t in episode.grants)
                first_arm = min(episode.grants, default=None)
                first_baseline = min(baseline.grants, default=None)
                paired = first_arm is not None and first_baseline is not None
                out['paired_first_grant_advance'] += paired and first_arm < first_baseline
                out['paired_first_grant_delay'] += paired and first_arm > first_baseline
                out['paired_first_grant_equal'] += paired and first_arm == first_baseline
                out['first_grant_only_in_arm'] += bool(episode.grants) and not baseline.grants
                out['first_grant_only_in_comparator'] += bool(baseline.grants) and not episode.grants
                out['early_grants'] += sum(t < EARLY for t in episode.grants)
                out['early_prb'] += sum(g * 3 for t, g in episode.grants.items() if t < EARLY)
                out['applied_grants'] += len(episode.grants)
                out['prb_slots'] += 3 * sum(episode.grants.values())
                out['grant_timeline_differs'] += episode.grants != baseline.grants
                out['gate_closed_missing_ids_differ'] += (not episode.gate) and episode.missed != baseline.missed
                if outcome_diff:
                    recovered = sorted(baseline.missed - episode.missed)
                    flips[arm].append({
                        'id': case, 'outcome_difference': outcome_diff, 'offered': len(episode.cohort),
                        'misses_arm': len(episode.missed), 'misses_comparator': len(baseline.missed),
                        'first_grant_arm_ns': first_arm, 'first_grant_comparator_ns': first_baseline,
                        'recovered_release_ns': {i: episode.target[i][0] for i in recovered},
                        'newly_late_ids': sorted(episode.missed - baseline.missed),
                    })
        if compare_exports and not legacy:
            summary = json.loads((ROOT/f'{directory.name}_{comparator}_summary.json').read_text())['overall']
            shared = ('n', 'active', 'compliant', 'wins', 'losses', 'total_misses', 'miss_difference',
                      'old_late_new', 'old_late_recovered', 'competing_late_new', 'competing_late_recovered',
                      'competing_difference', 'earlier', 'early_prb', 'prb_slots')
            for arm, tallies in compare.items():
                assert all(tallies[k] == summary[arm][k] for k in shared), (directory, arm, tallies)
        groups[comparator] = {k: dict(v) for k, v in compare.items()}
        witnesses[comparator] = dict(flips)
    controls = {}
    for left, right in (('ideal', 'rtt1000'), ('lost', 'local_expiry')):
        if {left, right} <= arms:
            controls[f'{left}/{right}'] = {
                'different_packet_outcomes': sum(m[left].missed != m[right].missed for m in arms_by_id.values()),
                'different_grant_timelines': sum(m[left].grants != m[right].grants for m in arms_by_id.values()),
            }
    return {'trace_count': len(rows), 'case_count': len(arms_by_id),
            'run_ids': len({d[0] for d in design_by_id.values()}),
            'instrumented_applied_events': not legacy, 'matched': groups,
            'compliance_flips': witnesses, 'cross_arm_exact_checks': controls}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('panels', nargs='+', type=Path)
    parser.add_argument('--compare-exports', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = {folder.name: audit_panel(folder, args.compare_exports) for folder in args.panels}
    report = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(report)
    else:
        print(report, end='')


if __name__ == '__main__':
    main()

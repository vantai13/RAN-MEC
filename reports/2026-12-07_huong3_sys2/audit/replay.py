"""Independently recompute calibration ranks, radio labels and selected certificate decisions."""
import argparse
from collections import Counter
import json
from pathlib import Path
from native_packets import from_events, literal_fifo, partition_bound

ROOT = Path(__file__).resolve().parents[1]
LADDER = ((3,3),(2,3),(2,5),(2,8),(2,10),(1,10),(1,11),(0,11))


def load(path):
    return json.loads(path.read_text())


def inspect(panel):
    records = load(ROOT / 'native' / panel / 'manifest.json')
    raw = {}
    for record in records:
        assert record['stop_ms'] >= 399 and record['return_code'] == 0
        result = from_events(ROOT / 'native' / record['path'], record['sha256'])
        assert result['plan_matches'], record
        raw[record['id']] = {**result, 'distance': record['distance'], 'run': record['ns3_run']}
    assert len(raw) == len(records) == len({row['run'] for row in raw.values()})
    return raw


def valid(raw, k, delay):
    return (raw['stage1_drops'] == 0 and raw['min_whole_supported'] >= k
            and raw['maximum_tail_ns'] <= delay * 1_000_000)


def independent_score(row):
    return next((i for i, (k, delay) in enumerate(LADDER) if valid(row,k,delay)), 99)


def audit_calibration(calibrator):
    rows = inspect('cal')
    scores = {i: independent_score(row) for i, row in rows.items()}
    official = load(calibrator)['methods']
    groups = {'primary': list(scores.values()),
              'distance_le_360': [scores[i] for i,row in rows.items() if row['distance'] <= 360]}
    for name, values in groups.items():
        rank = (19 * (len(values) + 1) + 19) // 20
        selected = sorted(values)[rank - 1] if rank <= len(values) else 99
        pair = list(LADDER[selected]) if selected < 99 else None
        assert official[name]['n'] == len(values) and official[name]['rank'] == rank
        assert official[name]['pair'] == pair, (official[name], rank, pair)
        assert {('inf' if v == 99 else str(v)): ct for v,ct in Counter(values).items()} == official[name]['histogram']
    return rows, {'episodes': len(rows), 'ranks': {name: official[name]['rank'] for name in groups},
                  'match': True}


def comparison(panel, official, rows):
    counts = Counter()
    with official.open() as stream:
        for line in stream:
            evaluated = json.loads(line)
            d, arm = evaluated['deadline'], evaluated['arm']
            row = rows[evaluated['id']]
            assert row['qtx'] == evaluated['q_tx'] and row['qif'] == evaluated['q_if']
            assert row['n'] == evaluated['eligible'] and row['misses'][d] == evaluated['packet_misses']
            assert row['compliant'][d] == evaluated['compliant']
            counts['label_rows'] += 1
            if arm == 'retrospective_valid_lattice' or not evaluated['issued']:
                continue
            k, delay = evaluated['k'], evaluated['tail_ms']
            if arm == 'retrospective_submit_replay':
                services = row['service_observed']
                assert (row['maximum_tail_ns'] <= delay * 1_000_000) == evaluated['valid']
            else:
                assert evaluated['valid'] == valid(row, k, delay), (panel, evaluated['id'], arm, evaluated['issues'])
                services = [k] * len(row['service_observed'])
            counts['validity_rows'] += 1
            if d <= delay:
                bound = None
            else:
                bound = literal_fifo(row['plan'], row['qtx'], services, d-delay)
                if arm in {'fixed_sys1','joint_primary','retrospective_submit_replay'} and d == 12:
                    assert bound == partition_bound(row['plan'],row['qtx'],services,d-delay)
                    counts['legacy_partition_rows'] += 1
            assert evaluated['bound'] == bound, (panel, evaluated['id'], arm, bound)
            assert evaluated['approve'] == (bound is not None and 20*bound <= row['n'])
            counts['bound_rows'] += 1
    return dict(counts)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--calibrator', type=Path, required=True)
    cli.add_argument('--heldout', type=Path)
    cli.add_argument('--shift', type=Path)
    args = cli.parse_args()
    cal, receipt = audit_calibration(args.calibrator)
    result = {'calibration': receipt}
    seen = {row['run'] for row in cal.values()}
    for panel in ('heldout','shift'):
        official = getattr(args,panel)
        if official:
            rows = inspect(panel)
            runs = {row['run'] for row in rows.values()}
            assert seen.isdisjoint(runs)
            seen |= runs
            result[panel] = comparison(panel, official, rows)
            result[panel]['episodes'] = len(rows)
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()

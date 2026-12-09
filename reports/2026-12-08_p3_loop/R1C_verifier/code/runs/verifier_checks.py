"""Check paired identities and report matched secondary-prediction contrasts."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
from statistics import mean

from runs.verifier_summary import CELL, primary, read_rows, save_csv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('raw', nargs='+', type=Path)
    parser.add_argument('--summary', type=Path, required=True)
    args = parser.parse_args()
    paths = sorted(path for root in args.raw for path in root.glob('*.csv'))
    raw = list(read_rows(paths))
    for root in args.raw:
        config = json.loads((root / 'configuration.json').read_text())
        complete = sum(path.parent == root for path in paths)
        assert 0 < complete <= config['designs']
        print(root.name, 'designs', complete, '/', config['designs'])
    pairs = list(read_rows([args.summary / 'pairs.csv']))
    cells = [row for row in read_rows([args.summary / 'cells.csv']) if primary(row)]
    ledger = defaultdict(lambda: defaultdict(dict))
    for row in raw:
        key = tuple(row[field] for field in CELL)
        seed = int(row['seed'])
        assert not 68000 <= seed <= 68999
        ledger[key][row['split'], seed][row['action']] = row
        assert int(row['loss']) == int(row['control_protected_met']) - int(row['protected_met'])
        assert row['protected_offered'] == row['control_protected_offered']
        assert int(row['waiting_loss']) == int(row['waiting_control_protected_met']) - int(row['waiting_protected_met'])
        assert int(row['loss_charged']) == int(row['loss']) + (
            int(row['waiting_loss']) if row['trigger'] == 'mobility' else 0)
    pair_index = defaultdict(list)
    for row in pairs:
        key = tuple(row[field] for field in CELL)
        action_rows = ledger[key]['test', int(row['seed'])]
        obj = row['objective']
        values = {a: int(arm[obj]) for a, arm in action_rows.items()}
        d, f, best = values[row['default']], values[row['fixed']], min(values.values())
        assert (d, f, best) == tuple(int(row[k]) for k in ('default_loss', 'fixed_loss', 'hindsight_loss'))
        assert int(row['headroom']) == f - best == int(row['v_hind']) - int(row['v_fixed'])
        pair_index[key, obj].append(row)
    output = []
    for cell in cells:
        key = tuple(cell[field] for field in CELL)
        obj = cell['objective']
        comparisons = pair_index[key, obj]
        assert len(comparisons) == int(cell['test_seeds'])
        assert abs(mean(int(row['headroom']) for row in comparisons) - float(cell['headroom_mean'])) < 1e-12
        assert (cell['loss_cell'] == 'True') == (mean(int(row['fixed_loss']) for row in comparisons) >= 0.5)
    print(f'Paired identities: {len(raw)} raw rows, {len(pairs)} scored seed pairs, {len(cells)} primary cells')
    timing = [row for row in cells if row['family'] == 'timing' and row['generator'] not in ('G2', 'G5')]
    for dimension, lo, hi in (('profile', 'cbr', 'burst'), ('speed_mps', '0.8333333333', '8.333333333'),
                               *(('parameter_ms', str(a), str(b)) for a, b in ((0, 2), (2, 5), (5, 10), (10, 20), (0, 20)))):
        groups = defaultdict(dict)
        for row in timing:
            if (row[dimension] not in (lo, hi) or
                    (dimension == 'parameter_ms' and row['trigger'] != 'mobility')):
                continue
            key = tuple(row[k] for k in CELL if k != dimension)
            groups[key][row[dimension]] = float(row['headroom_mean'])
        deltas = [values[hi] - values[lo] for values in groups.values() if len(values) == 2]
        if deltas:
            output.append(dict(dimension=dimension, level_a=lo, level_b=hi, pairs=len(deltas),
                               decreases=sum(d < -1e-9 for d in deltas), increases=sum(d > 1e-9 for d in deltas),
                               ties=sum(abs(d) <= 1e-9 for d in deltas), mean_delta_headroom=mean(deltas)))
    if output:
        save_csv(args.summary / 'contrasts.csv', output)
    for receiver in ('unordered', 'in_order'):
        procedures = [row for row in cells if row['family'] == 'procedure' and row['receiver'] == receiver]
        print(receiver, 'procedure cells', len(procedures))
        for action in ('G1', 'G2', 'G4', 'G6'):
            winners = n = 0
            for cell in procedures:
                key = tuple(cell[field] for field in CELL)
                for (split, _), choices in ledger[key].items():
                    if split == 'test':
                        n += 1
                        winners += int(choices[action]['loss']) == min(int(row['loss']) for row in choices.values())
            print(action, 'optimal incl ties', winners, '/', n)


if __name__ == '__main__':
    main()

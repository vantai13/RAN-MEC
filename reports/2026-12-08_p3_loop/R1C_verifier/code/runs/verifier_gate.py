"""Apply the R1C premise rule only to a complete release-clock production grid."""

import argparse
import json
from pathlib import Path

from runs.verifier_premise import WORKSPACE, choose_designs, design_key, manifest
from runs.verifier_summary import CELL, primary, read_rows, save_csv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('shards', nargs='+', type=Path)
    parser.add_argument('--manifest', type=Path, default=WORKSPACE / 'M10_v23/screen/production_manifest_6.jsonl')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    planned = {tuple(map(str, (*design_key(job), profile, speed))) for job, profile, speed in
               choose_designs(manifest(args.manifest), 'full')}
    expected = set()
    for design in planned:
        for w in ('100', '200'):
            for trigger, targets in (('maintenance', ('50', '100', '200')), ('mobility', ('0', '2', '5', '10', '20'))):
                expected.update((*design, w, 'timing', trigger, value, 'unordered') for value in targets)
            if design[1] not in ('G2', 'G5'):
                expected.update((*design, w, 'procedure', 'immediate', '0', r) for r in ('unordered', 'in_order'))
    observed = {}
    for shard in args.shards:
        config = json.loads((shard / 'configuration.json').read_text())
        if config['mode'] != 'full' or config['clock'] != 'release' or not config.get('competitor_tune'):
            parser.error(f'{shard} is not a production release-clock shard with byte-aware tuning')
        summary = shard.with_name(shard.name + '_summary')
        for row in read_rows([summary / 'cells.csv']):
            if not primary(row):
                continue
            key = tuple(row[field] for field in CELL)
            if key not in expected or key in observed or (row['train_seeds'], row['test_seeds']) != ('10', '10'):
                parser.error(f'Invalid or duplicate production cell {key}')
            observed[key] = row
    output = []
    for family, receiver in (('timing', 'unordered'), ('procedure', 'unordered'), ('procedure', 'in_order')):
        for cohort, generators in (('mechanism', ('G1', 'G3', 'G4', 'G6')), ('controls', ('G2', 'G5'))):
            keys = {key for key in expected if key[1] in generators and key[8] == family and key[-1] == receiver}
            if not keys:
                continue
            cells = [observed[key] for key in keys & observed.keys()]
            below = sum(row['headroom_ge_half'] == 'False' for row in cells)
            output.append(dict(family=family, receiver=receiver, cohort=cohort, expected=len(keys),
                               observed=len(cells), below_half=below,
                               loss_cells=sum(row['loss_cell'] == 'True' for row in cells),
                               rule_below=(3 * below >= 2 * len(keys)) if len(keys) == len(cells) else None))
    save_csv(args.out, output)
    main_rows = [row for row in output if row['cohort'] == 'mechanism' and row['receiver'] == 'unordered']
    if observed.keys() != expected:
        print(f'PENDING: {len(observed)}/{len(expected)} primary cells')
    else:
        print('KILL' if all(row['rule_below'] for row in main_rows) else 'STEP 2 ELIGIBLE')


if __name__ == '__main__':
    main()

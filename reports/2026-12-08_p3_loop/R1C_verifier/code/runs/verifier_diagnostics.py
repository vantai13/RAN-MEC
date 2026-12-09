"""Recheck the path-gap hypothesis on paired pilot cases without retuning."""

import argparse
from dataclasses import replace
from pathlib import Path

from runs.verifier_premise import (WORKSPACE, build_base, counts, manifest, prepare_seed, save_csv,
                                   design_key)
from runs.verifier_summary import DESIGN, read_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    jobs = manifest(WORKSPACE / 'M10_v23/screen/production_manifest_6.jsonl')
    by_label = {tuple(map(str, design_key(j))): j for j in jobs.values()}
    rows = []
    for row in read_rows(sorted(args.input.glob('*.csv'))):
        if (row['split'], row['family'], row['trigger'], row['parameter_ms'], row['action']) != (
                'test', 'timing', 'maintenance', '100', '0') or int(row['loss']) >= 0:
            continue
        job = by_label[tuple(row[key] for key in DESIGN[:5])]
        model, control, simulate, *_ = prepare_seed(
            build_base(job, row['profile'], float(row['speed_mps'])), job, int(row['seed']))
        lower, upper = int(row['protected_first']), int(row['protected_last'])
        def met(traffic):
            return counts(simulate(traffic, float(row['weight'])), lower, upper)['protected_met']
        reference = met(control.scenario.traffic)
        original = met(model.traffic)
        equal = met(replace(model.traffic, path_b=model.traffic.path_a))
        assert reference - original == int(row['loss'])
        rows.append({**{key: row[key] for key in DESIGN}, 'seed': row['seed'], 'window_ms': row['window_ms'],
                     'path_a_ms': model.traffic.path_a * model.radio.slot_ms,
                     'path_b_ms': model.traffic.path_b * model.radio.slot_ms,
                     'control_met': reference, 'original_met': original, 'equal_path_met': equal,
                     'offered': row['protected_offered'], 'original_loss': reference - original,
                     'equal_path_loss': reference - equal})
    save_csv(args.out, rows)
    print(f'{len(rows)} matched path-equalization comparisons')


if __name__ == '__main__':
    main()

"""Check whether an older CSV used the same EDF weights as byte-aware own-point tuning."""

import argparse
from pathlib import Path
from time import process_time

from runs.verifier_premise import (TRAIN, WORKSPACE, build_base, design_key, manifest, prepare_seed,
                                   save_csv, select_scheduler)
from runs.verifier_summary import DESIGN, read_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('raw_csv', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    start = process_time()
    rows = list(read_rows([args.raw_csv]))
    reference = rows[0]
    key = tuple(reference[field] for field in DESIGN)
    jobs = manifest(WORKSPACE / 'M10_v23/screen/production_manifest_6.jsonl')
    job = next(j for j in jobs.values() if tuple(map(str, design_key(j))) == key[:5])
    seeds = sorted({int(row['seed']) for row in rows if row['split'] == 'train'})
    assert tuple(seeds) == TRAIN
    base = build_base(job, reference['profile'], float(reference['speed_mps']))
    inputs = [prepare_seed(base, job, seed) for seed in seeds]
    selection = select_scheduler([(prepared[1], prepared[2]) for prepared in inputs], base)
    output = []
    for window, (weight, details) in selection.items():
        (old,) = {float(row['weight']) for row in rows if int(row['window_ms']) == window}
        output.append(dict(zip(DESIGN, key, strict=True)) | dict(window_ms=window, old_weight=old,
                           byte_floor_weight=weight, unchanged=old == weight, **details, seeds=len(seeds),
                           total_cpu_s=process_time() - start))
    save_csv(args.out, output)
    print(f'{args.raw_csv.name}: {output}')


if __name__ == '__main__':
    main()

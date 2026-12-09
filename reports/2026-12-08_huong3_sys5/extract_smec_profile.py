"""Extract field-identified measurements from an archived official SMEC checkout."""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from statistics import quantiles

COMMIT = 'ef885cf7ff5bc6d81555131c03fb09b16f6eb1f4'
REPO = 'https://github.com/smec-project/auto-evaluation'
PREFIX = 'measurements/e2e-results-compute-contention/ar/Dallas'
LEVELS = {'nostress': 0, 'sm-20': 20, 'sm-40': 40, 'sm-60': 60}
METRICS = {'latency_': 'end_to_end', 'process_': 'processing', 'shm_yolo_': 'inference'}
EXPECTED_HEADERS = {
    'end_to_end': ('Frame', 'E2E latency(ms)'),
    'processing': ('Frame', 'Processing Time (ms)'),
    'inference': ('Frame', 'Inference_Time_ms', 'Objects_Detected'),
}


def read_samples(archive):
    source = archive / PREFIX
    samples = []
    hashes = {}
    for path in sorted(source.glob('*/*.txt')):
        field = next((name for prefix, name in METRICS.items()
                      if path.name.startswith(prefix)), None)
        if field is None:
            continue
        profile = path.parent.name.removeprefix('results-process-').removeprefix('result-')
        level = LEVELS[profile]
        raw = path.read_bytes()
        name = str(path.relative_to(archive))
        hashes[name] = hashlib.sha256(raw).hexdigest()
        header, *lines = raw.decode().splitlines()
        if not all(word in header for word in EXPECTED_HEADERS[field]):
            raise ValueError(f'Unexpected header {header!r} in {path}')
        seen = set()
        for line in lines:
            if not line.strip():
                continue
            values = line.split()
            frame = int(values[0])
            delay = float(values[1])
            if delay < 0 or frame in seen:
                raise ValueError(f'Invalid frame or duration: {line!r} in {path}')
            seen.add(frame)
            samples.append((level, field, path.name, frame, delay))
    if len(hashes) != 48:
        raise ValueError(f'Expected 48 archived logs, found {len(hashes)}')
    return samples, hashes


def report(samples, hashes):
    groups = defaultdict(list)
    counts = defaultdict(set)
    for level, metric, file, frame, millis in samples:
        groups[level, metric, 'all'].append(millis)
        counts[level, metric, 'all'].add(file)
        if metric == 'inference' and frame != 0:
            groups[level, metric, 'steady_frame_gt_zero'].append(millis)
            counts[level, metric, 'steady_frame_gt_zero'].add(file)
    summary = {}
    for group, durations in sorted(groups.items()):
        level, metric, subset = group
        dist = quantiles(durations, n=100, method='inclusive')
        summary.setdefault(str(level), {}).setdefault(metric, {})[subset] = {
            'files': len(counts[group]), 'n': len(durations),
            'min_ms': min(durations), 'p10_ms': dist[9], 'p50_ms': dist[49],
            'p90_ms': dist[89], 'p95_ms': dist[94], 'p99_ms': dist[98],
            'max_ms': max(durations),
        }
    return {'repository': REPO, 'commit': COMMIT, 'prefix': PREFIX,
            'units': 'milliseconds', 'nominal_release_fps_from_paper_7_1': 30,
            'application_slo_ms_from_paper_7_1': 100,
            'timestamps': 'Per-file name and within-file frame index; no per-frame release clock.',
            'sha256': hashes, 'summary': summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--output', type=Path, default=Path('.'))
    args = parser.parse_args()
    samples, hashes = read_samples(args.archive)
    output = args.output
    with (output / 'smec_samples.csv').open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['contention_label', 'field', 'log', 'frame_id', 'duration_ms'])
        w.writerows(samples)
    (output / 'smec_profile.json').write_text(json.dumps(report(samples, hashes), indent=2) + '\n')


if __name__ == '__main__':
    main()

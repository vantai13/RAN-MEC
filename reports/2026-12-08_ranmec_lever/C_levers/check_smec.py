"""Recompute Brief C's descriptive SMEC numbers with Python's standard library."""

import csv
import re
from pathlib import Path
from statistics import median, quantiles


OUTPUT = Path(__file__).resolve().parent
DATA = Path('/home/vantai/papers/r2/ranmec')
DIRECTION = DATA / 'C_levers/smec/measurements/latency-decomposition'
AR = DATA / 'smec_full/measurements/e2e-results-compute-contention/ar/Dallas'
SLO_MS = 100


def load_rows(path, header_lines, columns):
    rows = [line.split() for line in path.read_text().splitlines()[header_lines:] if line.strip()]
    if len(rows) < 2 or any(len(row) < columns for row in rows):
        raise ValueError(f'Unexpected row layout in {path}')
    return rows


def describe(samples):
    return len(samples), median(samples), quantiles(samples, n=100, method='inclusive')[94]


def direction_summary():
    for city in ('Dallas', 'Nanjing', 'Seoul'):
        for direction in ('dl', 'ul'):
            files = {}
            for path in (DIRECTION / city / direction).glob('*.txt'):
                size = int(re.search(r'bytes(\d+)_', path.name)[1])
                if size in files:
                    raise ValueError(f'Duplicate probe size in {city}/{direction}: {size}')
                files[size] = path
            if set(files) != {5000, 10000, 20000, 50000, 100000, 200000}:
                raise ValueError(f'Unexpected size coverage in {city}/{direction}')
            for size, path in sorted(files.items()):
                is_uplink = direction == 'ul'
                sync_col = 4 if is_uplink else 6
                # UL has a header only. DL also has a dashed separator.
                rows = load_rows(path, header_lines=1 if is_uplink else 2, columns=sync_col + 1)
                sync_median = median(float(row[sync_col]) for row in rows)
                if is_uplink:
                    elapsed = [float(row[1]) + (float(row[2]) if size >= 1500 else 0) for row in rows]
                else:
                    elapsed = [float(row[4]) for row in rows]
                # Match filter_data in the authors' figure_measurements.py.
                adjusted = [
                    value - (float(row[sync_col]) - sync_median) / 2
                    for value, row in zip(elapsed, rows)
                ]
                n, p50, p95 = describe(adjusted)
                yield city, direction, size, n, f'{p50:.3f}', f'{p95:.3f}', path.relative_to(DATA)


def ar_summary():
    for label in ('nostress', 'sm-20', 'sm-40', 'sm-60'):
        for metric, directory, pattern in (
            ('end_to_end', f'result-{label}', 'latency_*.txt'),
            ('processing', f'results-process-{label}', 'process_*.txt'),
            ('inference', f'results-process-{label}', 'shm_yolo_*.txt'),
        ):
            files = sorted((AR / directory).glob(pattern))
            if len(files) != 4:
                raise ValueError(f'Expected four {metric} logs for {label}, got {len(files)}')
            rows = [row for path in files for row in load_rows(path, header_lines=1, columns=2)]
            # Exclude frame index zero in each inference log, as in the partial analysis.
            values = [float(row[1]) for row in rows if metric != 'inference' or int(row[0]) != 0]
            n, p50, p95 = describe(values)
            hits = sum(value <= SLO_MS for value in values) if metric == 'end_to_end' else ''
            yield label, metric, len(files), n, f'{p50:.3f}', f'{p95:.3f}', hits, (AR / directory).relative_to(DATA)


def write_csv(name, header, rows):
    with (OUTPUT / name).open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    direction = list(direction_summary())
    ar = list(ar_summary())
    write_csv('smec_direction.csv', ('city', 'direction', 'nominal_bytes', 'n', 'p50_ms', 'p95_ms', 'source'), direction)
    write_csv('smec_ar_dallas.csv', ('contention', 'metric', 'logs', 'n', 'p50_ms', 'p95_ms', 'hits_le_100ms', 'source'), ar)
    print(f'{len(direction)} direction logs, {sum(row[3] for row in direction)} completed probes')
    print(f'{sum(row[2] for row in ar)} AR logs, {sum(row[3] for row in ar if row[1] == "end_to_end")} logged E2E responses')
    for label, metric, logs, n, _, p95, hits, _ in ar:
        print(f'{label:8s} {metric:11s} logs={logs} n={n} p95={p95} ms' + (f' <=100 ms={hits}/{n}' if hits != '' else ''))


if __name__ == '__main__':
    main()

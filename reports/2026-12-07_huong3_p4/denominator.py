"""Exhaustive finite-window test for upper-bound denominator conservatism."""
import itertools
import time
from fractions import Fraction

import numpy as np
from numba import njit

from core import DESIGN, ROOT, approved, bound, matrix, on_offset, p1, sha, verify, write_jsonl


@njit
def _worst_by_volume(traces, floor, radius, initial, deadline, cap):
    max_misses = np.full(cap + 1, -1, dtype=np.int64)
    trace_ids = np.full(cap + 1, -1, dtype=np.int64)
    offset_ids = np.zeros(cap + 1, np.int64)
    for j in range(-radius, radius + 1):
        service = on_offset(floor, j)
        for a_idx in range(len(traces)):
            arrivals = traces[a_idx]
            backlog, misses, count = initial, 0, 0
            for t, a in enumerate(arrivals):
                work = backlog + a
                count += a
                misses += min(a, max(0, work - (service[t + deadline] - service[t])))
                backlog = max(0, work - (service[t + 1] - service[t]))
            if misses > max_misses[count]:
                max_misses[count] = misses
                trace_ids[count] = a_idx
                offset_ids[count] = j
    return max_misses, trace_ids, offset_ids


def worst_by_volume(traces, floor, radius, initial, deadline, cap):
    results = _worst_by_volume(traces, floor, radius, initial, deadline, cap)
    return tuple(array.tolist() for array in results)


def candidate_floors(peaks):
    level = (sum(peaks) + 2) // 4
    return {
        "flat": (level,) * 6,
        "flat_plus_two": (level + 2,) * 6,
        "dip_recovery": (level, level // 2, level + 3, level + 3, level, level),
        "peak_minus_one": tuple(x - 1 for x in peaks) + (level, level),
        "peak_matched": tuple(peaks) + (level, level),
    }


def make_rows():
    design = DESIGN["denominator"]
    i = 0
    for peaks, (rate, burst) in itertools.product(design["peaks"], design["buckets"]):
        arr = matrix(tuple(peaks), rate, burst)
        traces = np.asarray(p1.feasible_arrivals(arr, min(design["n_min"])), dtype=np.int64)
        cap = sum(peaks)
        volume_counts = np.bincount(traces.sum(axis=1), minlength=cap + 1)
        floors = candidate_floors(peaks)
        assert list(floors) == design["floor_patterns"]
        for (name, floor), deadline, initial, radius in itertools.product(
                floors.items(), design["deadline"], design["backlog"], design["clock_radius"]):
            full = int(bound(np.asarray(arr), np.asarray(floor), radius, initial, deadline))
            maxima, trace_ids, offsets = worst_by_volume(traces, np.asarray(floor), radius, initial, deadline, cap)
            assert all((m >= 0) == (freq > 0) for m, freq in zip(maxima, volume_counts, strict=True))
            for n_min in design["n_min"]:
                volumes = [n for n in range(n_min, cap + 1) if maxima[n] >= 0]
                assert volumes, (peaks, rate, burst, n_min)
                n_count = max(volumes, key=lambda n: maxima[n])
                n_ratio = max(volumes, key=lambda n: Fraction(maxima[n], n))
                count, num = maxima[n_count], maxima[n_ratio]
                assert Fraction(num, n_ratio) <= Fraction(count, n_min) <= Fraction(full, n_min)

                def example(n):
                    return {"arrivals": traces[trace_ids[n]].tolist(), "offset": offsets[n], "n": n, "misses": maxima[n]}

                yield {"id": i, "peak": peaks, "rate": rate, "burst": burst, "n_min": n_min,
                       "floor_pattern": name, "floor": floor, "deadline": deadline, "backlog": initial,
                       "clock_radius": radius, "feasible_min": volumes[0], "feasible_max": volumes[-1],
                       "traces": int(sum(volume_counts[n] for n in volumes)),
                       "worst_count": count, "worst_ratio": [num, n_ratio], "full_bound": full,
                       "exact_ratio_approve": approved(num, n_ratio), "count_approve": approved(count, n_min),
                       "bound_approve": approved(full, n_min),
                       "count_witness": example(n_count), "ratio_witness": example(n_ratio),
                       "maxima_by_volume": [maxima[n] for n in range(n_min, cap + 1)]}
                i += 1


def main():
    for lock in ("design.sha256", "input.sha256", "source.sha256"):
        verify(lock)
    start = time.perf_counter()
    path = ROOT / "denominator.jsonl"
    write_jsonl(path, make_rows())
    print(f"{path.name} {sha(path)} in {time.perf_counter()-start:.2f}s")


if __name__ == "__main__":
    main()

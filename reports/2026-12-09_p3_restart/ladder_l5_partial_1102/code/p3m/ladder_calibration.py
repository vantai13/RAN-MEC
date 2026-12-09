"""Reproduce EdgeWarp Table 4 with two nonnegative effective copy paths."""

from dataclasses import dataclass

import numpy as np

# SEC proceedings §6.4.1, Table 4. Use the table's 82.4 rather than the
# rounded/inconsistent 82.3 in the prose. MB means 10**6 bytes throughout.
TABLE4 = (
    (2.3, .041, 82.4, 6.8),
    (4.3, .471, 134.2, 45.5),
    (5.4, .573, 158.9, 62.8),
)
TABLE4_SUCCESS = .97
TOLERANCE = .10


@dataclass(frozen=True)
class CopyPath:
    fixed_ms: float
    processing_ms_per_mb: float

    def rate(self, link_gbps):
        """Serialize link transmission and application processing."""
        return 1 / (self.processing_ms_per_mb + 8 / link_gbps)

    def duration(self, size_mb, link_gbps):
        return self.fixed_ms + size_mb / self.rate(link_gbps)


def fit():
    """Weighted least squares in relative Table 4 prediction error."""
    size, frac, cold_ms, ew_ms = np.array(TABLE4).T
    p = TABLE4_SUCCESS

    def regression(design, target, scale):
        return np.linalg.lstsq(design / scale[:, None], target / scale, rcond=None)[0]

    cold_design = np.column_stack((np.ones(len(size)), size))
    cold = regression(cold_design, cold_ms, cold_ms)
    ew_design = p * np.column_stack((np.ones(len(size)), size * frac))
    warp = regression(ew_design, ew_ms - (1-p) * (cold_design @ cold), ew_ms)
    if min(cold[0], warp[0], cold[1]-8, warp[1]-8) < 0:
        raise ValueError("Calibration must respect nonnegative processing at 1 Gb/s")
    return CopyPath(cold[0], cold[1]-8), CopyPath(warp[0], warp[1]-8)


COLD, WARP = fit()


def edgewarp_transfer(size, fraction, link, lead_ms, correct):
    """Return blocking time from HO, copy volume and wasted copy volume."""
    static = size * (1 - fraction)
    background = min(static, max(0, lead_ms - WARP.fixed_ms) * WARP.rate(link))
    if not correct:
        return COLD.duration(size, link), size + background, background
    if lead_ms <= 0:
        return COLD.duration(size, link), size, 0.
    return WARP.duration(max(0, size - background), link), size, 0.


def verify():
    rows = []
    for size, dynamic, cold_obs, warp_obs in TABLE4:
        cold = COLD.duration(size, 1)
        warp_ok = edgewarp_transfer(size, dynamic, 1, 100, True)[0]
        warp_bad = edgewarp_transfer(size, dynamic, 1, 100, False)[0]
        warp = TABLE4_SUCCESS * warp_ok + (1-TABLE4_SUCCESS) * warp_bad
        cold_error, warp_error = abs(cold/cold_obs - 1), abs(warp/warp_obs - 1)
        rows.append((size, dynamic, cold_obs, cold, cold_error, warp_obs, warp, warp_error))
    if any(max(row[4], row[7]) > TOLERANCE for row in rows):
        raise AssertionError(("Table 4 calibration failed", rows))
    return rows


if __name__ == "__main__":
    import csv
    import sys

    print(f"cold={COLD} edgewarp={WARP}", file=sys.stderr)
    writer = csv.writer(sys.stdout)
    writer.writerow(("size_mb", "dynamic_fraction", "cold_source_ms", "cold_fit_ms",
                     "cold_relative_error", "edgewarp_source_ms", "edgewarp_fit_ms",
                     "edgewarp_relative_error"))
    writer.writerows(verify())

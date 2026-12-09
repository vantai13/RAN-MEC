"""Per-family copy paths and one-pass key-level EdgeWarp model."""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.optimize import nnls


# SEC proceedings §6.4.1 Table 4 and §6.4.2 Table 5.
TABLE4 = (
    (2.3, .041, 82.4, 6.8),
    (4.3, .471, 134.2, 45.5),
    (5.4, .573, 158.9, 62.8),
)
TABLE5 = (
    (.46, 1., 77., .04),
    (.71, 1., 89., 28.),
    (.95, 1., 145., 59.),
)
TABLE4_SUCCESS = .97
TOLERANCE = .10
KEY_MB = .001
BACKGROUND_PROCESSING_MS_PER_MB = 12.
UPDATE_HZ = {"carmap": 20., "emp": 50., "sim": 50.}


@dataclass(frozen=True)
class CopyPath:
    fixed_ms: float
    processing_ms_per_mb: float

    def rate(self, link_gbps):
        """MB per ms, including link and application processing."""
        return 1 / (self.processing_ms_per_mb + 8 / link_gbps)

    def duration(self, size_mb, link_gbps):
        return self.fixed_ms + size_mb / self.rate(link_gbps)


@lru_cache(maxsize=128)
def key_schedule(size_mb, dynamic_fraction, update_hz, link):
    """Return ordered keys, rates and their snapshot/arrival times after hint."""
    groups = ((0., size_mb * (1 - dynamic_fraction)), (update_hz, size_mb * dynamic_fraction))
    sizes, rates = [], []
    for rate, group_mb in sorted(groups):
        count = int(group_mb / KEY_MB)
        sizes.extend([KEY_MB] * count)
        rates.extend([rate] * count)
        tail = group_mb - count * KEY_MB
        if tail > 1e-12:
            sizes.append(tail)
            rates.append(rate)
    key_mb = np.array(sizes)
    cumulative = np.insert(np.cumsum(key_mb), 0, 0.)
    times = cumulative * (BACKGROUND_PROCESSING_MS_PER_MB + 8 / link)
    return key_mb, np.array(rates), times[:-1], times[1:]


@lru_cache(maxsize=2048)
def background_sync(size_mb, fraction, update_hz, link, lead_ms):
    """Return expected HO residual and wire volume of the background attempt."""
    if lead_ms <= 0:
        return size_mb, 0.
    key_mb, rates, starts, ends = key_schedule(size_mb, fraction, update_hz, link)
    completed = np.searchsorted(ends, lead_ms + 1e-9, side="right")
    fresh = np.exp(-rates[:completed] * (lead_ms - starts[:completed]) / 1000)
    residual = max(0., size_mb - float(key_mb[:completed] @ fresh))
    if residual < 1e-12:
        residual = 0.
    sent = min(size_mb, lead_ms / (BACKGROUND_PROCESSING_MS_PER_MB + 8 / link))
    return residual, sent


def fit(rows, family, correct_fraction, relative_warp):
    """Fit two nonnegative paths at 1 Gb/s using this family's rows alone."""
    size, dynamic, cold_ms, warp_ms = np.array(rows).T

    def regression(payload, target, scale, weight):
        design = weight * np.column_stack((np.ones(len(size)), payload))
        target = target - weight * 8 * payload
        return CopyPath(*nnls(design / scale[:, None], target / scale)[0])

    cold = regression(size, cold_ms, cold_ms, 1.)
    fallback = (1 - correct_fraction) * np.array([cold.duration(mb, 1) for mb in size])
    payload = np.array([background_sync(mb, frac, UPDATE_HZ[family], 1, 100)[0]
                        for mb, frac in zip(size, dynamic, strict=True)])
    scale = warp_ms if relative_warp else np.ones(len(size))
    warp = regression(payload, warp_ms - fallback, scale, correct_fraction)
    return cold, warp


@lru_cache(maxsize=None)
def paths(family):
    if family == "emp":
        return fit(TABLE5, "emp", 1., False)
    if family == "sim":
        return paths("carmap")
    if family == "carmap":
        return fit(TABLE4, "carmap", TABLE4_SUCCESS, True)
    raise ValueError(family)


def edgewarp_transfer(family, size, fraction, link, lead_ms, correct):
    """Return post-HO blocking time, total state wire MB and wrong-target MB."""
    cold, warp = paths(family)
    if lead_ms <= 0:
        return cold.duration(size, link), size, 0.
    residual, background = background_sync(size, fraction, UPDATE_HZ[family], link, lead_ms)
    if not correct:
        return cold.duration(size, link), size + background, background
    return warp.duration(residual, link), background + residual, 0.


def calibration_rows(family):
    source, table, success = (TABLE4, "Table 4", TABLE4_SUCCESS) if family == "carmap" else (
        TABLE5, "Table 5", 1.)
    for size, frac, cold_obs, warp_obs in source:
        cold = paths(family)[0].duration(size, 1)
        warp_ok = edgewarp_transfer(family, size, frac, 1, 100, True)[0]
        yield measured_row(family, table, "fit", size, frac, cold_obs, cold, warp_obs,
                           success * warp_ok + (1 - success) * cold)


def measured_row(family, source, role, size, frac, cold_obs, cold, warp_obs, warp):
    return dict(family=family, source=source, role=role, size_mb=size, dynamic_fraction=frac,
                cold_source_ms=cold_obs, cold_model_ms=cold, cold_error=abs(cold/cold_obs - 1),
                edgewarp_source_ms=warp_obs, edgewarp_model_ms=warp,
                edgewarp_error=abs(warp/warp_obs - 1), model_ratio=cold/warp)


def validation_rows():
    # Figure 13 log-axis medians approximated from the proceedings p. 12 render.
    for frac, cold_obs, warp_obs, ratio in ((.2, 91, 31, 2.9), (.6, 90, 39, 90/39),
                                          (1., 89, 53, 1.7)):
        cold = paths("sim")[0].duration(3, 1)
        warp = edgewarp_transfer("sim", 3, frac, 1, 100, True)[0]
        yield dict(measured_row("sim", "Figure 13", "held-out", 3., frac, cold_obs, cold,
                                warp_obs, warp), source_ratio=ratio,
                   ratio_error=abs((cold/warp)/ratio - 1))


if __name__ == "__main__":
    import csv
    import sys

    rows = []
    for family in ("carmap", "emp"):
        print(f"{family}: cold={paths(family)[0]} EdgeWarp={paths(family)[1]}", file=sys.stderr)
        rows.extend(calibration_rows(family))
    rows.extend(validation_rows())
    writer = csv.DictWriter(sys.stdout, fieldnames=tuple(rows[-1]))
    writer.writeheader()
    writer.writerows(rows)

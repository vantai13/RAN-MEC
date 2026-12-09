"""Exact integer optimum of an optimistic slot/PRB service model."""
from dataclasses import dataclass
from math import floor

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

from nr import N_PRB, SLOT_MS, UL_PHASES, grant_table


@dataclass(frozen=True)
class OracleResult:
    met: int
    individually_feasible: int
    method: str


def upper_bound(frames, channel, history, layers=1, half_size=False, time_limit=12):
    # Max over all grant sizes bounds each real TB even if the TB carries bytes
    # for several requests. Round upward to a whole byte per PRB.
    table = grant_table(layers)
    envelopes = [max((row[p] + p - 1) // p for p in range(1, N_PRB + 1))
                 for row in table]
    options = []
    for frame in frames:
        last = floor((frame.end - frame.compute - frame.dl) / SLOT_MS)
        slots = [t for t in range(frame.eligible_slot,
                                 min(last, channel.shape[1] - history))
                 if t % 10 in UL_PHASES]
        grant_rates = [(t, envelopes[channel[frame.ue, t + history]]) for t in slots]
        size = frame.size - frame.size // 2 if half_size else frame.size
        if N_PRB * sum(rate for _, rate in grant_rates) >= size:
            options.append((size, grant_rates))
    count = len(options)
    if not count:
        return OracleResult(0, 0, "individual_capacity")
    # Fast exact certificate when a constructive schedule meets every
    # individually feasible request, even with integral grant sizes.
    left = {}
    for size, times in sorted(options, key=lambda entry: entry[1][-1][0]):
        for slot, rate in times:
            available = left.get(slot, N_PRB)
            used = min(available, (size + rate - 1) // rate)
            left[slot] = available - used
            size -= used * rate
            if size <= 0:
                break
        if size > 0:
            break
    else:
        return OracleResult(count, count, "greedy_certificate")

    # Binary admission, continuous PRB sharing among individual requests.
    # Continuous variables allow one TB to carry several frames without
    # falsely shrinking the feasible set through per-frame PRB rounding.
    col = count
    row_idx, col_idx, coefficients = [], [], []
    all_slots = sorted({slot for _, times in options for slot, _ in times})
    slot_row = {slot: count + i for i, slot in enumerate(all_slots)}
    for job, (size, times) in enumerate(options):
        row_idx.append(job)
        col_idx.append(job)
        coefficients.append(-size)
        for slot, rate in times:
            row_idx.extend((job, slot_row[slot]))
            col_idx.extend((col, col))
            coefficients.extend((rate, 1))
            col += 1

    matrix = coo_matrix((coefficients, (row_idx, col_idx)),
                        shape=(count + len(all_slots), col)).tocsc()
    low = np.r_[np.zeros(count), np.full(len(all_slots), -np.inf)]
    high = np.r_[np.full(count, np.inf), np.full(len(all_slots), N_PRB)]
    score = np.r_[-np.ones(count), np.zeros(col - count)]
    integral = np.r_[np.ones(count), np.zeros(col - count)]
    result = milp(score, integrality=integral,
                  bounds=Bounds(0, np.r_[np.ones(count), np.full(col - count, N_PRB)]),
                  constraints=LinearConstraint(matrix, low, high),
                  options={"time_limit": time_limit, "mip_rel_gap": 0.0})
    if result.status != 0 or result.mip_gap > 1e-9:
        raise RuntimeError(f"No certified oracle optimum: {result.message}")
    return OracleResult(round(-result.fun), count, "milp")

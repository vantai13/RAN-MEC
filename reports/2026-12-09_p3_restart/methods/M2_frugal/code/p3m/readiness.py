"""Causal frame-readiness gates for the R2A handover controller."""

from functools import lru_cache
from itertools import product
from math import ceil, inf

import numpy as np

from p3m.coupling import BASELINES, baseline, ready_commit, static_radio
from p3m.migration import slots
from p3m.mobility import SLOT_MS

GUARDS = ((0., 8.), (1.5, 10.), (3., 12.), (1., 16.))
CAPS = (40, 100, 200)
MARGIN = (0., 1.5, 3.)
METHODS = {
    "M1": tuple((margin, delta, cap, 0.) for margin, delta in GUARDS for cap in CAPS),
    "M2": tuple((margin, delta, cap, MARGIN[(i+j) % len(MARGIN)])
                for i, (margin, delta) in enumerate(GUARDS) for j, cap in enumerate(CAPS)),
    "M_SAFE": tuple((margin, delta, cap, debt) for margin, delta in GUARDS
                    for cap, debt in zip(CAPS, (.5, 2., 5.), strict=True)),
    "M_RATE": tuple((margin, delta, cap, MARGIN[(i+j) % len(MARGIN)])
                    for i, (margin, delta) in enumerate(GUARDS) for j, cap in enumerate(CAPS)),
}
# R3A (Claude, 09/12/2026): rival-aware hold. M_HOLD keeps the M_SAFE commit rule with caps up to the
# shared 320 ms hold limit and rival-constrained tuning; M_RIV adds a stop on the cumulative extra airtime
# the protected flow uses on cell A compared with cell B. Budgets in slots of full-cell airtime, set from
# TRAIN seeds only (R3A_rivalhold/calib/airtime_calib.py: median C is about 49, 102, 196 slots at 50, 100, 200 ms).
ORIGINAL = ("M1", "M2", "M_SAFE", "M_RATE")
RIVAL_AWARE = ("M_HOLD", "M_RIV")
RIV_GUARDS = ((1.5, 10.), (3., 12.))
RIV_CAPS = (100, 200, 320)
RIV_DEBT = 2.
RIV_BUDGETS = (48., 96., 192.)
SMOOTH = 16
METHODS["M_HOLD"] = tuple((margin, delta, cap, RIV_DEBT, inf) for margin, delta in RIV_GUARDS for cap in RIV_CAPS)
METHODS["M_RIV"] = tuple((margin, delta, cap, RIV_DEBT, budget) for margin, delta in RIV_GUARDS
                         for cap in RIV_CAPS for budget in RIV_BUDGETS)
MATCHED_PREP = {"B3A": BASELINES["B3"],
                "B3S": tuple(product((3, 4, 6, 8), (0, 40, 80)))}
# R3A-b (Claude, 09/12/2026, after the Gemini G2 critique and before any R3A test outcome was seen): fair static
# hold baselines with the copy start of the methods and the same decoupled ready commit as B0-B3. S_WAIT holds a
# fixed time after the anchor, B2A is the A3/TTT grid of B2. Both use the rival-constrained train selection of
# M_HOLD and M_RIV; S_WAIT_P is S_WAIT with the protected-first selection of the round-2 arms.
STATIC_HOLD = ("S_WAIT", "B2A", "S_WAIT_P")
WAIT_GRID = tuple((3, wait, residual) for wait in (0, 40, 80, 120, 160, 240, 320) for residual in (.5, 2., 5.))
MATCHED_PREP |= {"S_WAIT": WAIT_GRID, "B2A": BASELINES["B2"], "S_WAIT_P": WAIT_GRID}
CONSTRAINED = (*RIVAL_AWARE, "S_WAIT", "B2A")


def copy_information(ep):
    start = min(ep.anchor, ep.hint) if ep.hint_correct else ep.anchor
    wasted_until = ep.anchor if not ep.hint_correct and ep.hint < ep.anchor else None
    return start, wasted_until


@lru_cache(maxsize=16384)
def radio_bytes(radio, mcs, phase, duration):
    return sum(radio.capacities(mcs, radio.symbols(phase+j))[radio.prbs] for j in range(duration))


def slot_fit(ep, t, estimate, next_frame, use_rate):
    """Bound the service after the predicted edge break and interruption."""
    depart = max(next_frame, t + estimate)
    available = max(t + ep.interruption, depart + ep.traffic.path_b)
    slack = next_frame + ep.traffic.deadline - available
    if slack <= 0:
        return False
    if not use_rate:
        return True
    radio = ep.scenario.radio
    mcs = int(ep.mcs[1, t])
    capacity = radio_bytes(radio, mcs, available % len(radio.tdd), slack)
    return capacity >= ep.traffic.frame_mean + ep.traffic.frame_sd


def airtime_stop(ep, budget, limit):
    """First slot in [anchor, limit] where the causal cumulative extra airtime exceeds the budget."""
    if budget == inf:
        return None
    rate = ep.traffic.frame_mean * ep.cell.fps * SLOT_MS / 1000
    lo = max(0, ep.anchor - SMOOTH + 1)
    cap = ep.capacity[:, lo:limit+1].astype(float)
    c = np.concatenate((np.zeros((2, 1)), np.cumsum(cap, axis=1)), axis=1)
    i = np.arange(1, cap.shape[1] + 1)
    first = np.maximum(0, i - SMOOTH)
    smooth = (c[:, i] - c[:, first]) / (i - first)
    smooth = smooth[:, ep.anchor - lo:]
    extra = np.maximum(0., rate/np.maximum(smooth[0], 1.) - rate/np.maximum(smooth[1], 1.))
    hit = np.flatnonzero(np.cumsum(extra) > budget)
    return ep.anchor + int(hit[0]) if hit.size else None


def controller(ep, arm, knobs):
    start, wrong_until = copy_information(ep)
    if arm == "B3A":
        return baseline(ep, "B3", knobs, prep=(start, wrong_until))
    if arm in STATIC_HOLD:
        return baseline(ep, "B2", knobs, prep=(start, wrong_until), fixed_wait=arm != "B2A")
    if arm == "B3S":
        requested, ho, reason = static_radio(ep, *knobs)
        return ep.plan(requested, start, max(ho, start), reason, wrong_until)
    guard, delta_max, cap, extra = knobs[:4]
    budget = knobs[4] if len(knobs) > 4 else inf
    limit = min(ep.limit, ep.anchor + slots(cap, SLOT_MS))
    copy, _ = ep.copy(start)
    aligned = arm == "M2"
    use_rate = arm == "M_RATE"
    prediction_margin = slots(extra if aligned or use_rate else 0, SLOT_MS)
    period = 1000 / (ep.cell.fps * SLOT_MS)
    pos = int(np.searchsorted(ep.releases, ep.anchor, side="left"))
    last = int(ep.releases[pos - 1]) if pos else ep.anchor - ceil(period)
    a = ep.slow[0, ep.anchor:limit+1]
    b = ep.slow[1, ep.anchor:limit+1]
    danger = np.flatnonzero((a < ep.cell.qout + guard) | (b-a > delta_max))
    safe_end = ep.anchor + int(danger[0]) if danger.size else limit
    chosen, reason = safe_end, "radio_safety" if danger.size else "wait_cap"
    search_through = chosen + int(not danger.size)
    stop = airtime_stop(ep, budget, limit) if arm == "M_RIV" else None
    if stop is not None and stop < chosen:
        chosen, reason, search_through = stop, "rival_budget", stop
    if ep.fail_a < chosen:
        search_through, reason = ep.fail_a, "rf_recovery"
    for t in range(ep.anchor, search_through):
        while pos < len(ep.releases) and ep.releases[pos] <= t:
            last = int(ep.releases[pos])
            pos += 1
        if aligned and t-last not in (1, 2):
            continue
        next_frame = max(t, ceil(last + period) - prediction_margin)
        estimate = slots(ep.model.blocking_ms(copy.estimate[t-start]), SLOT_MS)
        if slot_fit(ep, t, estimate, next_frame, use_rate):
            chosen, reason = t, "frame_ready"
            break
    ho = ep.radio_interval(chosen)[0]
    commit = max(ho, start)
    if arm in ("M_SAFE", *RIVAL_AWARE) and reason != "frame_ready":
        commit = ready_commit(ep, start, commit, extra)
    elif arm == "M_RATE" and reason != "frame_ready" and ep.model.blocking_ms(copy.estimate[commit-start]) > ep.cell.budget:
        # Avoid a full-state emergency freeze if it exceeds even the application budget.
        commit = ready_commit(ep, start, commit, 2.)
    return ep.plan(chosen, start, commit, reason, wrong_until, safe_until=safe_end)

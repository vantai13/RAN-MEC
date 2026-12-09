"""Causal frame-readiness gates for the R2A handover controller."""

from functools import lru_cache
from itertools import product
from math import ceil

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
MATCHED_PREP = {"B3A": BASELINES["B3"],
                "B3S": tuple(product((3, 4, 6, 8), (0, 40, 80)))}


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


def controller(ep, arm, knobs):
    start, wrong_until = copy_information(ep)
    if arm == "B3A":
        return baseline(ep, "B3", knobs, prep=(start, wrong_until))
    if arm == "B3S":
        requested, ho, reason = static_radio(ep, *knobs)
        return ep.plan(requested, start, max(ho, start), reason, wrong_until)
    guard, delta_max, cap, extra = knobs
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
    if arm == "M_SAFE" and reason != "frame_ready":
        commit = ready_commit(ep, start, commit, extra)
    elif arm == "M_RATE" and reason != "frame_ready" and ep.model.blocking_ms(copy.estimate[commit-start]) > ep.cell.budget:
        # Avoid a full-state emergency freeze if it exceeds even the application budget.
        commit = ready_commit(ep, start, commit, 2.)
    return ep.plan(chosen, start, commit, reason, wrong_until, safe_until=safe_end)

"""R3A rival-aware hold (Claude, 09/12/2026): reductions, monotonicity and causality of the airtime stop."""

from math import inf

import numpy as np

from p3m.mobility import Cell, EpisodeInputs, SLOT_MS
from p3m.readiness import METHODS, ORIGINAL, RIVAL_AWARE, SMOOTH, airtime_stop, controller

CELLS = (Cell(env="uma", size=50, bw=1, fps=90, load=.9, speed=30),
         Cell(env="umi", size=10, bw=1, fps=60, load=.7, speed=3))
SEEDS = (18000, 18003, 18007)


def episodes():
    for cell in CELLS:
        for seed in SEEDS:
            yield EpisodeInputs(cell, seed)


def test_grids_keep_round_two_methods_and_add_two_arms():
    assert ORIGINAL == ("M1", "M2", "M_SAFE", "M_RATE")
    assert set(METHODS) == {*ORIGINAL, *RIVAL_AWARE}
    assert len(METHODS["M_HOLD"]) == 6 and len(METHODS["M_RIV"]) == 18
    assert all(k[4] == inf for k in METHODS["M_HOLD"])


def test_hold_without_budget_reduces_to_m_safe():
    for ep in episodes():
        assert controller(ep, "M_HOLD", (1.5, 10., 100, 2., inf)) == controller(ep, "M_SAFE", (1.5, 10., 100, 2.))
        assert controller(ep, "M_RIV", (3., 12., 200, 2., 1e12)) == controller(ep, "M_HOLD", (3., 12., 200, 2., inf))


def test_smaller_budget_never_hands_over_later():
    for ep in episodes():
        hos = [controller(ep, "M_RIV", (1.5, 10., 320, 2., b)).ho for b in (0., 48., 96., 192., inf)]
        assert hos == sorted(hos)


def test_zero_budget_matches_a_direct_computation():
    for ep in episodes():
        limit = ep.limit
        rate = ep.traffic.frame_mean * ep.cell.fps * SLOT_MS / 1000
        first = None
        for t in range(ep.anchor, limit + 1):
            a = ep.capacity[0, t-SMOOTH+1:t+1].mean()
            b = ep.capacity[1, t-SMOOTH+1:t+1].mean()
            if rate/max(a, 1.) - rate/max(b, 1.) > 0:
                first = t
                break
        assert airtime_stop(ep, 0., limit) == first


def test_airtime_stop_is_causal():
    checked = 0
    for ep in episodes():
        stop = airtime_stop(ep, 96., ep.limit)
        if stop is None:
            continue
        saved = ep.capacity.copy()
        try:
            ep.capacity[:, stop+1:] = ep.capacity[:, stop+1:] // 7 + 3
            assert airtime_stop(ep, 96., ep.limit) == stop
        finally:
            ep.capacity[:] = saved
        checked += 1
    assert checked > 0

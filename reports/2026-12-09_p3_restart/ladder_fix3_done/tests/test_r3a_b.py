"""R3A-b fair static hold baselines (Claude, 09/12/2026)."""

from p3m.coupling import BASELINES, baseline, ready_commit
from p3m.migration import slots
from p3m.mobility import Cell, EpisodeInputs, SLOT_MS
from p3m.readiness import CONSTRAINED, MATCHED_PREP, STATIC_HOLD, WAIT_GRID, controller, copy_information

CELLS = (Cell(env="uma", size=50, bw=1, fps=90, load=.9, speed=30),
         Cell(env="umi", size=10, bw=1, fps=60, load=.7, speed=3))


def test_static_hold_grids_and_selection_sets():
    assert set(STATIC_HOLD) <= set(MATCHED_PREP)
    assert len(WAIT_GRID) == 21 and MATCHED_PREP["B2A"] == BASELINES["B2"]
    assert "S_WAIT_P" not in CONSTRAINED and {"M_HOLD", "M_RIV", "S_WAIT", "B2A"} <= set(CONSTRAINED)


def test_fixed_wait_hands_over_at_anchor_plus_wait_and_commits_when_ready():
    for cell in CELLS:
        for seed in (18000, 18004):
            ep = EpisodeInputs(cell, seed)
            start, wrong = copy_information(ep)
            for knobs in WAIT_GRID[::4]:
                plan = controller(ep, "S_WAIT", knobs)
                assert plan == controller(ep, "S_WAIT_P", knobs)
                requested = ep.anchor + slots(knobs[1], SLOT_MS)
                ho = ep.radio_interval(requested)[0]
                assert plan.ho == ho and plan.copy_start == start
                assert plan.commit == ready_commit(ep, start, max(ho, start), knobs[2])


def test_b2a_is_b2_with_the_method_copy_start():
    for cell in CELLS:
        ep = EpisodeInputs(cell, 18002)
        prep = copy_information(ep)
        for knobs in BASELINES["B2"]:
            assert controller(ep, "B2A", knobs) == baseline(ep, "B2", knobs, prep=prep)

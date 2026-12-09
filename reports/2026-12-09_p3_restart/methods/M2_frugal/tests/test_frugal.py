from types import SimpleNamespace

import numpy as np
import pytest

from p3m.coupling import Evaluation
from p3m.frugal import M2_OPTIONS, THRESHOLDS, gated_plan, observed_margin, select_arm
from p3m.ladder import RADIO, arm_plan
from runs.frugal_run import ORACLE_CELLS, stratified
from runs.frugal_score import frontier
from runs.ladder import PILOT_CELLS, observations


@pytest.mark.parametrize("gate,threshold", THRESHOLDS.items())
def test_exact_gate_boundary_and_missing_hint(gate, threshold):
    assert select_arm(threshold, gate) == "L1"
    assert select_arm(None, gate) == "L1"
    assert select_arm(threshold + .001, gate) == "L4"


def test_observed_margin_does_not_use_any_later_slot():
    ep = SimpleNamespace(delta=np.array([5.0, 4.0, -10.0]))
    assert observed_margin(ep, 1, 3) == 0
    ep.delta[2] = 100
    assert observed_margin(ep, 1, 3) == 0


def test_new_schedule_is_one_of_the_fixed_ladder_plans():
    ep = Evaluation(PILOT_CELLS[2], 18000, "slot").ep
    assert len(set(M2_OPTIONS)) == len(RADIO) * len(THRESHOLDS) == 24
    decisions = set()
    for _, knobs in M2_OPTIONS:
        radio = knobs[:2]
        l4 = arm_plan(ep, "L4", radio, True)
        observe = observations(ep, l4, knobs[0])["hint"]
        logged_margin = None if observe is None else observe["a3_margin_db"]
        assert observed_margin(ep, l4.hint_slot, knobs[0]) == logged_margin
        selected = select_arm(logged_margin, knobs[2])
        decisions.add(selected)
        for branch in (True, False):
            assert gated_plan(ep, knobs, branch) == arm_plan(ep, selected, radio, branch)
    assert decisions == {"L1", "L4"}


def test_stratification_covers_every_level_and_has_four_oracle_cells():
    main, main_coverage = stratified("main_carmap", 24)
    sensitivity, sensitivity_coverage = stratified("sensitivity", 16)
    assert len(set(main + sensitivity)) == 40
    assert set(PILOT_CELLS).issubset(main + sensitivity)
    assert len(ORACLE_CELLS) == 4
    assert main_coverage["marginal_levels"] == 23
    assert sensitivity_coverage["marginal_levels"] == 42


def test_frontier_handles_strict_and_equal_points():
    scores = ((1, 1), (1, 2), (1, 2), (2, 2), (3, 3))
    assert list(frontier(range(len(scores)), lambda i: scores[i][0], lambda i: scores[i][1])) == [1, 2, 4]

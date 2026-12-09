import math

import numpy as np
import pytest

from p3m.coupling import Evaluation
from p3m.ladder import (
    GRIDS, PILOT_SEEDS, arm_plan, cell_for, choose_oracle, mose_rounds,
)
from p3m.ladder_calibration import TABLE4, TOLERANCE, edgewarp_transfer, verify
from p3m.migration import StateMigration, timeline
from p3m.mobility import COHORT_W, SLOT_MS
from runs.ladder import design, metrics, rank


CELL = cell_for("carmap23", "umi", 30, 60, 15, 5)


@pytest.mark.parametrize("row", verify())
def test_table4(row):
    assert row[4] <= TOLERANCE and row[7] <= TOLERANCE


def test_wrong_target_consumes_bytes_and_falls_back():
    size, dynamic, *_ = TABLE4[-1]
    fallback, sent, waste = edgewarp_transfer(size, dynamic, 1, 100, False)
    assert fallback == edgewarp_transfer(size, dynamic, 1, 0, False)[0]
    assert waste > 0 and math.isclose(sent, size + waste)


def test_crn_and_fixed_cohort():
    reference = Evaluation(CELL, PILOT_SEEDS[0], "slot").ep
    for arm, knobs in GRIDS.items():
        episode = Evaluation(CELL, PILOT_SEEDS[0], "slot").ep
        arm_plan(episode, arm, knobs[-1])
        for name in ("mcs", "capacity", "slow", "delta", "releases", "deadlines"):
            np.testing.assert_array_equal(getattr(reference, name), getattr(episode, name))
        np.testing.assert_array_equal(reference.rival_mcs, episode.rival_mcs)
        np.testing.assert_array_equal(reference.windows, episode.windows)
        assert reference.hint == episode.hint
        assert reference.hint_correct == episode.hint_correct
    other = Evaluation(CELL, PILOT_SEEDS[1], "slot").ep
    assert not np.array_equal(reference.slow[0], other.slow[0])


def test_no_cutover_against_itself_has_zero_loss():
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    plan = evaluation.ep.control()
    for i, baseline in enumerate(evaluation.score(plan)):
        row = metrics(evaluation, plan, i, baseline)
        assert row["rival_met"] == row["rival_reference_met"]
        assert row["inter_edge_mb"] == 0


def test_zero_dynamic_precopy_converges_in_one_round():
    model = StateMigration(2.3, 0, 0, 1, 2)
    trace = timeline(model, 0, 400, (), SLOT_MS, 60)
    assert trace.completed[trace.first_complete - 1] == 0
    assert trace.completed[trace.first_complete] == 1
    assert not any(trace.residual[trace.first_complete:])
    assert mose_rounds(model, 100) == 1


def test_mose_last_round_fits_even_at_radio_cap():
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    ep = evaluation.ep
    for offset, ttt, cap in GRIDS["L3"]:
        plan = arm_plan(ep, "L3", (offset, ttt, cap))
        if "precopy_" in plan.reason:
            rounds = int(plan.reason.rsplit("_", 1)[-1])
            assert ep.copy(plan.copy_start)[0].completed[plan.commit - plan.copy_start] == rounds
            assert (plan.end_break - plan.ho) * SLOT_MS <= cap


def test_oracle_against_every_arm_and_unpruned_menu():
    from p3m.ladder import oracle_menu

    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    options = {(arm, grid[-1]): arm_plan(evaluation.ep, arm, grid[-1])
               for arm, grid in GRIDS.items()}
    winners, sanity = choose_oracle(evaluation, options)
    all_plans = (*options.values(), *(plan for _, plan in oracle_menu(evaluation.ep)))
    for i in range(len(COHORT_W)):
        assert winners[i][2] == max(evaluation.score(plan)[i].met for plan in all_plans)
    assert sanity["comparisons"] == len(options) * len(COHORT_W)
    assert sanity["minimum_margin"] >= 0


def test_shared_tuning_has_no_natural_handover_filter():
    ordinary, capped = GRIDS["L1"][0], GRIDS["L1"][-1]
    a, b = ("L1", ordinary), ("L1", capped)
    def score(met, rival):
        return ({"met": met, "rival_met": rival, "rival_offered": 20,
                 "rival_reference_met": 20},) * 2
    assert rank((a, b), ({a: score(8, 20), b: score(9, 18)},), 1) == b
    assert rank((a, b), ({a: score(8, 19), b: score(8, 20)},), 1) == b
    assert rank((a, b), ({a: score(8, 20), b: score(8, 20)},), 1) == a


def test_tuning_counts_rival_frames_before_reporting_percentage_points():
    a, b = (("L1", knobs) for knobs in (GRIDS["L1"][0], GRIDS["L1"][-1]))

    def score(rival_met, rival_offered):
        return ({"met": 8, "rival_met": rival_met, "rival_offered": rival_offered,
                 "rival_reference_met": rival_offered},) * 2

    values = ({a: score(9, 10), b: score(10, 10)},
              {a: score(100, 100), b: score(98, 100)})
    assert rank((a, b), values, 1) == a


def test_sourced_region_excludes_sensitivities():
    cells = design()
    assert sum(cell.region == "sourced_profiles" for cell in cells) == 756
    assert len(cells) == len(set(cells)) == 791

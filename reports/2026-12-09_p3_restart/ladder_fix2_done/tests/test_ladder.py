import numpy as np
import pytest

from p3m.coupling import Evaluation
from p3m.ladder import (
    GRIDS, OPTIONS, PILOT_SEEDS, arm_plan, cell_for, choose_oracle, mose_rounds, radio_plan,
)
from p3m.ladder_calibration import (
    TOLERANCE, UPDATE_HZ, background_sync, calibration_rows, edgewarp_transfer, paths,
)
from p3m.migration import StateMigration, timeline
from p3m.mobility import COHORT_W, SLOT_MS
from runs.ladder import design, metrics, rank


CELL = cell_for("carmap23", "umi", 30, 60, 15, 5)


@pytest.mark.parametrize("row", list(calibration_rows("carmap")))
def test_table4(row):
    assert row["cold_error"] <= TOLERANCE
    assert row["edgewarp_error"] <= TOLERANCE


@pytest.mark.parametrize("row", list(calibration_rows("emp")))
def test_table5_reports_model_misses(row):
    family = cell_for("emp046", "uma", 30, 60, 10, 5)
    assert family.region == "emp_model_sensitivity"
    assert row["edgewarp_error"] > TOLERANCE
    assert row["cold_model_ms"] == paths("emp")[0].duration(row["size_mb"], 1)
    assert row["cold_error"] == pytest.approx(abs(row["cold_model_ms"] / row["cold_source_ms"] - 1))
    assert row["edgewarp_error"] == pytest.approx(
        abs(row["edgewarp_model_ms"] / row["edgewarp_source_ms"] - 1)
    )


def test_zero_update_rate_needs_no_residual_after_key_scan():
    residual, sent = background_sync(2.3, .471, 0., 1, 100)
    assert residual == 0.
    assert sent == pytest.approx(2.3)
    dirty, _ = background_sync(2.3, .471, 20., 1, 100)
    assert 0 < dirty < 2.3 * .471


@pytest.mark.parametrize("family", ("carmap", "emp", "sim"))
@pytest.mark.parametrize("correct", (True, False))
def test_no_lead_takes_family_cold_path(family, correct):
    assert edgewarp_transfer(family, 2.3, .471, 1, 0., correct) == (
        paths(family)[0].duration(2.3, 1), 2.3, 0.
    )


def test_partial_key_resends_and_wrong_target_wastes_wire_bytes_once():
    # 0.03 ms at 50 MB/s sends one full key and half of a second key.
    size, frac, lead = .003, 0., .03
    residual, background = background_sync(size, frac, UPDATE_HZ["emp"], 1, lead)
    assert residual == pytest.approx(.002)
    assert background == pytest.approx(.0015)
    fallback, sent, waste = edgewarp_transfer("emp", size, frac, 1, lead, False)
    assert fallback == paths("emp")[0].duration(size, 1)
    assert waste == pytest.approx(background)
    assert sent == pytest.approx(size + waste)
    _, sent_ok, waste_ok = edgewarp_transfer("emp", size, frac, 1, lead, True)
    assert sent_ok == pytest.approx(background + residual)
    assert waste_ok == 0.


def test_edgewarp_fallback_plan_uses_cold_timing_and_keeps_wasted_bytes():
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    ep = evaluation.ep
    knobs = GRIDS["L4"][0]
    cold = arm_plan(ep, "L1", knobs)
    ep.hint = cold.ho
    ep.hint_correct = False
    no_lead = arm_plan(ep, "L4", knobs)
    assert no_lead.copy_start == cold.copy_start
    assert no_lead.copied_mb == cold.copied_mb
    assert no_lead.wrong_mb == 0.
    assert evaluation.score(no_lead) == evaluation.score(cold)

    ep.hint -= 60
    wrong = arm_plan(ep, "L4", knobs)
    _, sent = background_sync(CELL.size, CELL.dynamic, UPDATE_HZ[CELL.family], CELL.bw,
                              (cold.ho - ep.hint) * SLOT_MS)
    assert wrong.copy_start == ep.hint
    assert wrong.wrong_mb == pytest.approx(sent)
    assert wrong.copied_mb == pytest.approx(cold.copied_mb + sent)
    assert wrong.commit == cold.commit
    assert wrong.end_break == cold.end_break
    assert evaluation.score(wrong) == evaluation.score(cold)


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


def test_no_cutover_matches_source_control():
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    ep = evaluation.ep
    simulated = radio_plan(ep, ep.stop, ep.stop, ep.stop, ep.stop, "no handover")
    reference = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    for i, baseline in enumerate(reference.score(reference.ep.control())):
        row = metrics(evaluation, simulated, i, baseline)
        assert row["met"] == baseline.met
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
    options = {key: arm_plan(evaluation.ep, *key) for key in OPTIONS}
    winners, sanity = choose_oracle(evaluation, options)
    all_plans = (*options.values(), *(plan for _, plan in oracle_menu(evaluation.ep)))
    for i in range(len(COHORT_W)):
        assert winners[i][2] == max(evaluation.score(plan)[i].met for plan in all_plans)
    assert sanity["comparisons"] == len(options) * len(COHORT_W)
    assert sanity["minimum_margin"] >= 0
    del options[("L4", GRIDS["L4"][0])]
    with pytest.raises(ValueError, match="every arm/knob"):
        choose_oracle(evaluation, options)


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
    assert sum(cell.region == "sourced_profiles" for cell in cells) == 324
    assert len(cells) == len(set(cells)) == 785
    assert {cell.profile for cell in cells} == {
        "carmap23", "carmap43", "carmap54", "emp046", "sim20", "sim60", "sim100",
    }
    for profile in {cell.profile for cell in cells}:
        main = [cell for cell in cells if cell.profile == profile and cell.panel == "main"]
        assert {(cell.env, cell.speed) for cell in main} == {
            ("uma", 3), ("uma", 30), ("uma", 60), ("umi", 3), ("umi", 30), ("umi", 60),
        }

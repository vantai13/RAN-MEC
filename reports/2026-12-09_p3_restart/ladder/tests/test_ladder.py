import numpy as np
import pytest

from p3m.coupling import Evaluation
from p3m.ladder import (
    GRIDS, OPTIONS, PILOT_SEEDS, RADIO, arm_plan, cell_for, copy_plan, hint_at, mose_rounds, radio_plan,
)
from dataclasses import replace

from p3m.ladder_oracle import choose_oracle, slot_bounds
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


def test_edgewarp_branches_have_identical_speculation_and_warp_reactive_ablation():
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    ep = evaluation.ep
    knobs = GRIDS["L4"][0]
    cold = arm_plan(ep, "L1", knobs, False)
    reactive = arm_plan(ep, "L1-ew", knobs, True)
    correct = arm_plan(ep, "L4", knobs, True)
    wrong = arm_plan(ep, "L4", knobs, False)
    assert correct.state_transfers[0] == wrong.state_transfers[0]
    assert correct.copy_start == wrong.copy_start == hint_at(ep, cold.ho)
    assert correct.ho == wrong.ho == reactive.ho == cold.ho
    assert reactive.copy_start == reactive.ho
    assert reactive.copied_mb == ep.model.mb
    assert wrong.wrong_mb == pytest.approx(wrong.state_transfers[0][1])
    assert wrong.copied_mb == pytest.approx(cold.copied_mb + wrong.wrong_mb)
    assert wrong.end_break == cold.end_break


def test_crn_and_fixed_cohort():
    reference = Evaluation(CELL, PILOT_SEEDS[0], "slot").ep
    episode = Evaluation(CELL, PILOT_SEEDS[0], "slot").ep
    for arm, knobs in GRIDS.items():
        for correct in (True, False):
            plan = arm_plan(episode, arm, knobs[-1], correct)
            if plan.hint_slot is not None and arm != "L5-coord":
                assert plan.hint_slot < plan.ho
    for name in ("mcs", "capacity", "slow", "delta", "releases", "deadlines"):
        np.testing.assert_array_equal(getattr(reference, name), getattr(episode, name))
    np.testing.assert_array_equal(reference.rival_mcs, episode.rival_mcs)
    np.testing.assert_array_equal(reference.windows, episode.windows)
    assert not hasattr(episode, "hint_correct")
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
        plan = arm_plan(ep, "L3", (offset, ttt, cap), True)
        if "precopy_" in plan.reason:
            rounds = int(plan.reason.rsplit("_", 1)[-1])
            assert plan.rounds == rounds
            assert plan.target_met
            assert (plan.end_break - plan.ho) * SLOT_MS <= cap
            assert plan.state_transfers[0][0] > plan.ho
        else:
            assert plan.target_met == ((plan.end_break - plan.copy_start) * SLOT_MS <= cap)


def test_oracle_against_every_arm_and_unpruned_sampled_grid():
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "solo", link_mode="legacy")
    ep = evaluation.ep
    options = {key: arm_plan(ep, *key, True) for key in OPTIONS}
    winners, sanity = choose_oracle(evaluation, options, grid_replays=None, hold_step=80)
    requested, starts, earliest, bounds, _ = slot_bounds(evaluation, hold_step=80)
    valid = bounds[:, :, 0] >= 0
    for h, c in zip(*np.where(valid), strict=True):
        plan = copy_plan(ep, requested[h], starts[h], earliest + int(c), "brute force")
        for w, outcome in enumerate(evaluation.score(plan)):
            assert outcome.met == bounds[h, c, w] <= winners[w][2]
    assert sanity["exact"] == [True, True]
    assert sanity["comparisons"] == len(options) * len(COHORT_W)
    assert sanity["minimum_margin"] >= 0
    del options[("L4", GRIDS["L4"][0])]
    with pytest.raises(ValueError, match="every arm/knob"):
        choose_oracle(evaluation, options)


def test_simapp_88100_oracle_recovers_review_off_grid_commit():
    cell = cell_for("sim100", "uma", 3, 90, 15, 10)
    evaluation = Evaluation(cell, 88100, "slot")
    ep = evaluation.ep
    witness = copy_plan(ep, ep.anchor, hint_at(ep, ep.anchor),
                        ep.anchor - 120, "C01 60 ms before HO")
    assert witness.ho - witness.commit == 120
    assert evaluation.score(witness)[1].offered == 80
    options = {key: arm_plan(ep, *key, True) for key in OPTIONS}
    winners, sanity = choose_oracle(evaluation, options)
    assert 72 <= winners[1][2] <= sanity["upper_bound"][1] <= 80


def test_equal_configuration_counts_and_anchor_timer():
    assert {len(grid) for grid in GRIDS.values()} == {24}
    assert set(RADIO) <= set(GRIDS["L4"])
    ep = Evaluation(CELL, PILOT_SEEDS[0], "slot").ep
    correct = arm_plan(ep, "REF", (3, 80, 0, "anchor_timer"), True)
    wrong = arm_plan(ep, "REF", (3, 80, 0, "anchor_timer"), False)
    assert correct.ho == wrong.ho == ep.radio_interval(ep.anchor + 160)[0]
    assert correct.state_transfers[0] == wrong.state_transfers[0]
    assert wrong.copy_start == wrong.ho


def test_shared_link_fifo_precedes_payload_and_state_precedes_both():
    from types import SimpleNamespace
    from p3m.ladder_link import arrivals
    from p3m.mobility import Plan

    ep = SimpleNamespace(releases=np.array([1]), sizes=np.array([40_000]), stop=10,
                         cell=SimpleNamespace(bw=1, cross=0),
                         traffic=SimpleNamespace(path_a=0, path_b=0),
                         edge_departures=lambda *_: np.array([1]))
    plan = Plan(1, 1, 1, 8, 8, state_transfers=((1, .05, .1),))
    arrival, fifo_ready, _ = arrivals(ep, plan, fifo_bytes=20_000)
    assert (arrival[0], fifo_ready) == (3, 3)
    arrival, fifo_ready, _ = arrivals(ep, plan, fifo_bytes=20_000, share_state=False)
    assert (arrival[0], fifo_ready) == (2, 2)


def test_payload_departing_before_ho_and_arriving_after_ho_uses_link():
    from types import SimpleNamespace
    from p3m.ladder_link import arrivals, path_inputs
    from p3m.mobility import Plan

    ep = SimpleNamespace(releases=np.array([2]), sizes=np.array([40_000]), stop=20,
                         cell=SimpleNamespace(bw=1, cross=2),
                         traffic=SimpleNamespace(path_a=3, path_b=3),
                         edge_departures=lambda *_: np.array([2]))
    plan = Plan(3, 3, 8, 8, 8)
    assert path_inputs(ep, plan)[2].tolist() == [False]
    assert path_inputs(ep, plan, legacy_route=True)[2].tolist() == [False]
    assert arrivals(ep, plan)[0].tolist() == [10]
    assert arrivals(ep, plan, details=True)[3].tolist() == [1]


def test_payload_sent_target_to_source_is_forwarded_back_after_ho():
    from types import SimpleNamespace
    from p3m.ladder_link import arrivals
    from p3m.mobility import Plan

    ep = SimpleNamespace(releases=np.array([4]), sizes=np.array([40_000]), stop=20,
                         cell=SimpleNamespace(bw=1, cross=2),
                         traffic=SimpleNamespace(path_a=0, path_b=0),
                         edge_departures=lambda *_: np.array([4]))
    plan = Plan(6, 6, 3, 3, 3)
    old, _, _, old_hops = arrivals(ep, plan, details=True, v4_route=True)
    new, _, _, hops = arrivals(ep, plan, details=True)
    assert (old[0], old_hops[0]) == (9, 1)
    assert (new[0], hops[0]) == (14, 2)
    congested = replace(plan, state_transfers=((9, .04, .08),))
    assert arrivals(ep, congested)[0].tolist() == [15]



def paired(values):
    return tuple(dict(correct=episode, wrong=episode) for episode in values)


def test_shared_tuning_has_no_natural_handover_filter():
    ordinary, capped = GRIDS["L1"][0], GRIDS["L1"][-1]
    a, b = ("L1", ordinary), ("L1", capped)
    def score(met, rival):
        return ({"met": met, "rival_met": rival, "rival_offered": 20,
                 "rival_reference_met": 20},) * 2
    assert rank((a, b), paired(({a: score(8, 20), b: score(9, 18)},)), 1, .929) == b
    assert rank((a, b), paired(({a: score(8, 19), b: score(8, 20)},)), 1, .929) == b
    assert rank((a, b), paired(({a: score(8, 20), b: score(8, 20)},)), 1, .929) == a


def test_tuning_counts_rival_frames_before_reporting_percentage_points():
    a, b = (("L1", knobs) for knobs in (GRIDS["L1"][0], GRIDS["L1"][-1]))

    def score(rival_met, rival_offered):
        return ({"met": 8, "rival_met": rival_met, "rival_offered": rival_offered,
                 "rival_reference_met": rival_offered},) * 2

    values = ({a: score(9, 10), b: score(10, 10)},
              {a: score(100, 100), b: score(98, 100)})
    assert rank((a, b), paired(values), 1, .929) == a


def test_sourced_region_excludes_sensitivities():
    cells = design()
    assert sum(cell.region == "sourced_profiles" for cell in cells) == 324
    assert len(cells) == len(set(cells)) == 785
    main, sensitivity = design("main_carmap"), design("sensitivity")
    assert len(main) == 324 and len(sensitivity) == 461
    assert set(main).isdisjoint(sensitivity) and set(main) | set(sensitivity) == set(cells)
    assert {cell.profile for cell in cells} == {
        "carmap23", "carmap43", "carmap54", "emp046", "sim20", "sim60", "sim100",
    }
    for profile in {cell.profile for cell in cells}:
        main = [cell for cell in cells if cell.profile == profile and cell.panel == "main"]
        assert {(cell.env, cell.speed) for cell in main} == {
            ("uma", 3), ("uma", 30), ("uma", 60), ("umi", 3), ("umi", 30), ("umi", 60),
        }


@pytest.mark.parametrize("changes", ({"rivals": 4}, {"interruption": 50}, {"speed": 20},
                                        {"trace_class": "train", "accuracy": .977}, {"panel": "link10"}))
def test_panel_mismatch_is_rejected(changes):
    with pytest.raises(ValueError, match="manifest panel"):
        replace(CELL, **changes).region

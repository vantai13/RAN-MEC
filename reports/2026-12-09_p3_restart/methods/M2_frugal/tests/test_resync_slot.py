"""Analytical slot witnesses and integration of the two-break migration."""

from dataclasses import asdict, replace
import json
from math import inf
from types import SimpleNamespace

import numpy as np
import pytest

from p3m.coupling import Evaluation
from p3m.coupling import static_radio
from p3m.ladder import (
    DEEPFACE_PHASE_ARM, GRIDS, MAIN_OPTIONS, OPTIONS, PILOT_SEEDS, PUBLISHED, REPLAY_OPTIONS,
    arm_plan, cell_for, hint_at, round_overhead,
)
from p3m.ladder_link import arrivals
from p3m.migration import StateMigration, slots
from p3m.mobility import SLOT_MS, EpisodeInputs, Plan
from p3m.resync_slot import MEASURED_PHASE_MS, attempt, projected_delta, sustained, trace


MODEL = StateMigration(1, .5, 5, 8, 1)
CELL = cell_for("carmap23", "umi", 30, 60, 15, 5)


def test_zero_input_archive_only():
    a = attempt(MODEL, 10, [], 0, inf, source_setup_ms=1, create_ms=3)
    assert (a.checkpoint_end, a.archive_start, a.archive_end, a.restore_end) == (11, 16, 18, 19)
    assert a.first_ready(18) is None
    assert a.first_ready(19) == a.drain_at == 19
    assert a.progress(19) == (1., 0., 0, 0.)


def test_infinite_replay_removes_service_backlog_but_keeps_forwarding():
    inputs = [(10, 750_000), (11, 750_000), (12, 750_000)]
    slow = attempt(MODEL, 10, inputs, 500, 1.5)
    fast = attempt(MODEL, 10, inputs, 500, inf)
    assert fast.replay_end == (15, 16, 18)
    assert slow.replay_end == (18, 21, 23)
    assert fast.progress(15)[:3] == (1., 1., 1)
    assert slow.progress(16) == (1., 1.5, 0, 0.375)
    assert slow.progress(20)[2:] == pytest.approx((1, 1.875))
    assert fast.first_ready(20) == 18


def test_wrong_hint_falls_back_with_archive_and_input_bytes_once():
    ep = EpisodeInputs(replace(CELL, lead=500), PILOT_SEEDS[0])
    radio = (3, 40)
    l1 = arm_plan(ep, "L1", radio, False)
    l5 = arm_plan(ep, "L5", (*radio, 3), False)
    correct = arm_plan(ep, "L5", (*radio, 3), True)
    hint = hint_at(ep, l1.ho)
    assert hint < l1.ho and l5.reason.endswith("wrong_hint_l1")
    assert (l5.ho, l5.resume, l5.commit, l5.end_break) == (l1.ho, l1.resume, l1.commit, l1.end_break)
    assert l5.early_freeze == correct.early_freeze == (hint, l5.resync.checkpoint_end)
    assert l5.state_transfers[0] == correct.state_transfers[0]
    assert all(finish <= l1.ho for _, finish, _ in l5.input_transfers)
    assert sum(n for _, _, n in l5.input_transfers) == pytest.approx(l5.resync.wrong_replay_mb * 1e6)
    assert l5.resync.aborted_at == l1.ho
    assert l5.resync.wrong_archive_mb == ep.model.mb
    assert l5.resync.wrong_replay_mb > 0
    assert l5.wrong_mb == l5.resync.wrong_archive_mb + l5.resync.wrong_replay_mb
    assert l5.copied_mb == l1.copied_mb + l5.wrong_mb


def test_wrong_hint_stops_in_flight_checkpoint_before_l1():
    ep = EpisodeInputs(replace(CELL, lead=.5), PILOT_SEEDS[0])
    l1 = arm_plan(ep, "L1", (3, 0), False)
    l5 = arm_plan(ep, "L5", (3, 0, 3), False)
    assert l5.resync.aborted_at == l1.ho
    assert l5.end_break == l1.end_break + l5.early_freeze[1] - l1.ho
    assert l5.state_transfers[0][0] - l1.state_transfers[0][0] == l5.early_freeze[1] - l1.ho
    assert l5.wrong_mb == 0


def test_horizon_and_partial_waste():
    a = attempt(MODEL, 0, [(1, 750_000), (2, 750_000)], 90, 3)
    stopped = trace(a, 5, 5, 3, 1., aborted_at=5)
    assert stopped.wrong_archive_mb == 1
    assert stopped.wrong_replay_mb == 1.
    assert stopped.input_items == 2
    assert stopped.archive_mb == stopped.replay_mb == stopped.replayed_items == 0
    unfinished = trace(a, 4, 5, 3, 1.)
    assert unfinished.archive_mb == 1 and unfinished.replay_mb == 1.
    assert not unfinished.complete


@pytest.mark.parametrize("profile", ["carmap23", "emp046", "sim100"])
@pytest.mark.parametrize("arm", ["L5", DEEPFACE_PHASE_ARM])
def test_no_lead_and_rlf_start_at_real_handover(profile, arm):
    cell = cell_for(profile, "umi", 30, 60, 15, 5)
    ep = EpisodeInputs(replace(cell, lead=0), PILOT_SEEDS[0])
    ep.fail_a = ep.anchor - 2
    plan = arm_plan(ep, arm, (3, 0, 3), True)
    assert plan.ho == ep.fail_a == plan.copy_start == plan.commit
    assert plan.reason == "rf_recovery|reactive"
    assert plan.resync.input_items == 0
    assert plan.end_break == plan.resync.restore_end
    overhead = round_overhead(ep)
    phases = (overhead // 2, overhead - overhead // 2) if arm == "L5" else tuple(
        slots(ms, SLOT_MS) for ms in MEASURED_PHASE_MS)
    assert plan.resync.checkpoint_end - plan.resync.source_start == phases[0]
    assert plan.resync.restore_end - plan.resync.archive_end == phases[1]
    assert plan.resync.archive_start == plan.resync.checkpoint_end
    assert plan.resync.archive_end - plan.resync.archive_start == slots(ep.model.mb / ep.model.mb_ms, SLOT_MS)
    assert plan.state_transfers == ((plan.resync.archive_start, ep.model.mb, ep.model.mb_ms),)


@pytest.mark.parametrize("arm,knobs", [("L4", (3, 320)), ("L5", (3, 320, 3)),
                                       ("REF", (3, 320, 0, "ready")),
                                       ("REF", (3, 320, 0, "anchor_timer"))])
def test_rlf_before_scheduled_hint_has_identical_reactive_branches(arm, knobs):
    ep = EpisodeInputs(CELL, PILOT_SEEDS[0])
    ep.fail_a = ep.anchor - 2
    correct, wrong = (arm_plan(ep, arm, knobs, branch) for branch in (True, False))
    assert correct == wrong
    assert (correct.ho, correct.hint_slot, correct.copy_start) == (ep.fail_a, None, ep.fail_a)


def test_rlf_after_scheduled_hint_shortens_lead_without_moving_hint():
    ep = EpisodeInputs(CELL, PILOT_SEEDS[0])
    requested, _, _ = static_radio(ep, 3, 0)
    ep.fail_a = requested - 2
    ep._intervals.clear()
    plan = arm_plan(ep, "L5", (3, 0, 3), True)
    assert plan.ho == ep.fail_a
    assert plan.hint_slot == plan.copy_start == hint_at(ep, requested)
    assert plan.ho - plan.hint_slot == 198


def test_resync_input_uses_slots_ahead_of_handover_fifo_and_payload():
    ep = SimpleNamespace(releases=np.array([1]), sizes=np.array([40_000]), stop=10,
                         cell=SimpleNamespace(bw=1, cross=0),
                         traffic=SimpleNamespace(path_a=0, path_b=0),
                         edge_departures=lambda *_: np.array([1]))
    plan = Plan(1, 1, 0, 8, 8, state_transfers=((0, .05, .1),),
                input_transfers=((1., 2., 50_000.),))
    arrival, fifo_ready, _ = arrivals(ep, plan, fifo_bytes=20_000)
    assert (arrival[0], fifo_ready) == (3, 3)
    arrival, fifo_ready, _ = arrivals(ep, replace(plan, input_transfers=()), fifo_bytes=20_000)
    assert (arrival[0], fifo_ready) == (2, 2)


def test_two_separate_breaks_and_deadline_expiry():
    ep = SimpleNamespace(releases=np.array([0, 2, 3, 4, 5, 6, 7, 9, 11]),
                         deadlines=np.array([8, 4, 9, 15, 15, 15, 15, 15, 20]),
                         _paths={}, traffic=SimpleNamespace(catchup_fps=1000), stop=30)
    depart = EpisodeInputs.edge_departures
    np.testing.assert_array_equal(depart(ep, 6, 10, (2, 5)), [0, 30, 5, 10, 12, 14, 30, 30, 14])
    np.testing.assert_array_equal(depart(ep, 6, 10, (2, 7)), depart(ep, 2, 10))


def test_coordinator_fit_is_causal_and_timer_resets():
    history = np.arange(14, dtype=float) * .25 + 3
    forecast = projected_delta(history, 5, 10)
    np.testing.assert_allclose(forecast[1:], history[1:] + 2.5)
    history[8:] = -100
    np.testing.assert_array_equal(projected_delta(history, 5, 10)[:8], forecast[:8])
    ticks = np.arange(8) * 40
    mask = np.array([False, True, True, False, True, True, True, True])
    assert sustained(mask, ticks, 0, 280, 80) == 240
    assert sustained(mask, ticks, 0, 240, 80) is None


@pytest.mark.parametrize("family", ["L5", "L5-coord", DEEPFACE_PHASE_ARM])
def test_resync_arm_shares_input_and_radio_draws(family):
    evaluation = Evaluation(CELL, PILOT_SEEDS[0], "slot")
    ep = evaluation.ep
    reference = Evaluation(CELL, PILOT_SEEDS[0], "slot").ep
    for knobs in GRIDS[family]:
        plan = arm_plan(ep, family, knobs, True)
        json.dumps(asdict(plan), allow_nan=False)
        for name in ("delta", "mcs", "capacity", "releases", "sizes", "deadlines", "windows"):
            np.testing.assert_array_equal(getattr(ep, name), getattr(reference, name))
        assert evaluation.score(plan)[1].offered == int(reference.windows[1].sum())
    main_arms = {key[0] for key in MAIN_OPTIONS}
    assert main_arms == {*(key[0] for key in OPTIONS), "L5"}
    assert len([key for key in MAIN_OPTIONS if key[0] == "L5"]) == 24
    assert DEEPFACE_PHASE_ARM not in PUBLISHED
    assert [knobs for arm, knobs in REPLAY_OPTIONS if arm == DEEPFACE_PHASE_ARM] == list(GRIDS["L5"])

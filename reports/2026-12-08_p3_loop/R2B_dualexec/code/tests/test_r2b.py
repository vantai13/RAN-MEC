from dataclasses import replace

import pytest

from p3m.dualexec import DrainGate, Frame, REPLAY_HIGH, REPLAY_LOW, SeedRun, marker_floor, replay_multiplier
from p3m.migration import MigrationPlan, StateMigration, edgewarp_calibration, slots, timeline
from p3m.traffic import Packet, protected_deliveries
from runs.r2b import matched_baseline, oracle
from runs.r2b_config import BUDGETS, Cell, options, scenario


def packet(pid, release, arrival, deadline):
    return Packet(pid, pid, 0, 20, release, arrival, deadline, "new", pid)


def test_r1a_copy_known_answer_and_conditional_fallback():
    calibrated = edgewarp_calibration(2.3, .041, 82.4, 6.8)
    assert calibrated.blocking_ms(2.3) == pytest.approx(82.4)
    model = StateMigration(2, .25, 100, 8, 2)
    copies = timeline(model, 0, 8, (), .5, 100)
    assert copies.residual == pytest.approx((2, 2, 2, 2, .2, .05, .05, .05, .05))
    traffic = replace(scenario(Cell()).traffic, generator="G3", path_a=2, path_b=2,
                      deadline=8, catchup_fps=None)
    source = [(t, 100, i) for i, t in enumerate((9, 10, 12, 15, 18, 20))]
    plan = MigrationPlan(10, 12, 6, 1, fallback=4, predicted_downtime=6, minimum_air=1)
    fallback = replace(traffic, migration=plan)
    assert tuple(a for _, _, a, _, _ in protected_deliveries(fallback, source, .5)) == (
        11, 13, 15, 20, 20, 22)
    stopped = replace(traffic, migration=replace(plan, fallback=0))
    assert tuple(a for _, _, a, _, _ in protected_deliveries(stopped, source, .5)) == (
        11, 13, 20, 20, 20, 22)


def test_marker_known_answer_from_r1b():
    traffic = replace(scenario(Cell()).traffic, generator="G6", cutover=20, path_a=6,
                      path_b=1, hold_flush=10)
    source = [(19, 15, 0), (20, 15, 1), (29, 15, 2)]
    old, first_new = 25, 21
    floor = marker_floor(first_new, old, 10)
    assert [old, max(floor, first_new), max(floor, 30)] == [
        row[2] for row in protected_deliveries(traffic, source, .5)] == [25, 31, 31]


def test_drain_uses_delayed_completion_and_deadline_is_inclusive():
    inherited = {(10, 0): ((10,), (11,))}
    fresh = packet(12, 4, 6, 12)
    drained = DrainGate({6: [(fresh,)]}, inherited.copy(), feedback=2)
    assert drained(6, (), {10: 5}) == ()
    assert drained(7, (), {10: 5, 11: 7}) == ()
    assert drained(8, (), {10: 5, 11: 7}) == ()
    assert drained(9, (), {10: 5, 11: 7}) == (replace(fresh, arrival=9),)
    expired = DrainGate({6: [(fresh,)]}, inherited, feedback=2)
    assert expired(6, (), {}) == ()
    assert expired(10, (), {}) == ()
    assert expired(11, (), {}) == (replace(fresh, arrival=11),)


def test_drain_discards_fresh_already_dead_and_does_not_advance_physical_arrival():
    expired = packet(12, 4, 6, 8)
    future = packet(13, 7, 12, 17)
    gate = DrainGate({6: [(expired,)], 12: [(future,)]},
                     {(9, 0): ((10,),)}, feedback=2)
    assert gate(6, (), {}) == ()
    assert gate(10, (), {}) == ()
    assert gate(11, (), {}) == ()
    assert gate(12, (), {}) == (future,)


@pytest.fixture(scope="module")
def sample():
    cell = Cell(cv=0, hold=0)
    return SeedRun(cell, scenario(cell), 18000)


def test_control_scores_zero_loss_and_no_intervention_matches_m10(sample):
    plan = sample.fixed(sample.prepared)
    # Force a target ready already at the anchor for the feature-off reduction.
    plan = replace(plan, cut=sample.anchor, ready=sample.anchor, overlap=0)
    assert sample.route(plan) == sample.nominal
    assert sample.evaluate(plan, 1) == sample.control_score(1)
    for w, score in sample.control_score(1).items():
        assert score["met"] - sample.evaluate(plan, 1)[w]["met"] == 0
        assert score["offered"] > 0
        assert score["dup_air_bytes"] == 0


def test_duplicate_copies_arrive_separately_with_same_logical_frame(sample):
    first = next(f for f in sample.frames if f.release >= sample.ready)
    plan = sample.fixed(first.release + 1)
    route = sample.route(plan)
    duplicate_idx = sample.frames.index(first)
    assert route.arrivals[duplicate_idx] == (first.release + sample.traffic.path_a,
                                             first.release + sample.traffic.path_b)
    selected = sample.route(replace(plan, copy_rule="deadline"))
    assert len(selected.arrivals[duplicate_idx]) <= 1
    score = sample.run_route(route, 1)[100]
    assert score["dup_gnb_bytes"] == first.size
    assert 0 <= score["dup_air_bytes"] <= first.size


def test_bounded_readiness_and_causal_observation(sample):
    assert replay_multiplier(0, 18000) == 1
    assert all(REPLAY_LOW <= replay_multiplier(cv, 18000) <= REPLAY_HIGH for cv in (.25, .5, 1))
    choices = [sample.action("M2", (40, 0)), sample.action("M2q", (40, 0))]
    for p in choices:
        assert p.cut <= sample.limit
        assert p.overlap * sample.slot <= 40
    committed = max(p.cut for p in choices)
    past = sample.control
    sample.control = replace(past, trace=tuple(row if t < committed else (0,) * len(row)
                                               for t, row in enumerate(past.trace)))
    sample.forecast_cache.clear()
    try:
        assert choices == [sample.action("M2", (40, 0)), sample.action("M2q", (40, 0))]
    finally:
        sample.control = past
        sample.forecast_cache.clear()


def test_zero_hold_keeps_both_readiness_arms_without_epoch_wait(sample):
    for arm in ("M1", "M2"):
        plan = sample.action(arm, (40, 0))
        assert plan.hold == "none"
        assert sample.route(plan).held == ()


def test_overlap_matching_and_oracle_dominance(sample):
    baseline = {(name, (cap,)): dict(met=30 + cap, rival_met=10, be_bytes=10, overlap=cap,
                                    dup_air_bytes=0, dup_gnb_bytes=0)
                for name, cap in (("a", 0), ("b", 10))}
    assert matched_baseline(baseline, 5) == (("a", (0,)), ("b", (10,)), .5)
    plans = tuple(sample.action(name, params) for name in ("B1", "B3", "M2", "M2q", "M2e")
                  for params in options(sample.cell, name, 10))
    winners, _, _ = oracle(sample, 1, plans)
    for (w, budget), (outcome, plan) in winners.items():
        assert budget in BUDGETS and plan.overlap * sample.slot <= budget
        feasible = [sample.evaluate(p, 1)[w]["met"] for p in plans if p.overlap * sample.slot <= budget]
        assert outcome["met"] >= max(feasible)
    assert sample.ends[200] - sample.ends[100] == slots(100, sample.slot)

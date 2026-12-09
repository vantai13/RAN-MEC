"""Analytic witnesses and regression against the M10 slot runner."""

from dataclasses import replace
from random import Random

import numpy as np
import pytest

from p3m.coupling import BASELINES, Evaluation, baseline
from p3m.mobility import Cell, EpisodeInputs, SLOT_MS, first_a3, first_failure
from p3m.sim import Episode
from p3m.traffic import generate, protected_deliveries, protected_source


def test_ttt_has_to_survive_a_drop_and_rlf_charges_full_timer():
    delta = [0., 4.5, 4., 4.1, 4.5, 4.5, 3.9]
    assert first_a3(delta, 3, 2, 0, 6, 1) == 5
    a = np.array([0, -7, -7, 0, -8, -8, -8, -8, 0])
    assert first_failure(a, -6, 2, 0, len(a)) == 6
    assert first_failure(a, -6, 4, 0, len(a)) == len(a)


def test_dispatch_retains_m10_g3_semantics_and_cross_path_is_symmetric():
    ep = EpisodeInputs(Cell(env="uma"), 18000)
    tr = ep.traffic
    commit = int(ep.releases[np.searchsorted(ep.releases, ep.anchor)])
    end = commit + 11
    expected = list(protected_deliveries(replace(tr, generator="G3", cutover=commit,
                                                downtime=end-commit),
                                        protected_source(tr, SLOT_MS, Random(ep.seed)), SLOT_MS))
    plan = replace(ep.control(), commit=commit, end_break=end, ho=commit)
    arrival = ep.ingress(plan)
    source = protected_source(tr, SLOT_MS, Random(ep.seed))
    for logical, _, at, _, _ in expected:
        got = arrival[source[logical][2]]
        assert got == at if at is not None else got >= ep.stop
    early_radio = ep.ingress(replace(plan, ho=commit-100))
    late_radio = ep.ingress(replace(plan, ho=commit+100))
    before, after = int(np.searchsorted(ep.releases, commit))-1, int(np.searchsorted(ep.releases, end))
    assert early_radio[before] == arrival[before] + ep.cell.cross/SLOT_MS
    assert late_radio[after] == arrival[after] + ep.cell.cross/SLOT_MS


def test_solo_latest_ingress_agrees_with_scalar_service():
    run = Evaluation(Cell(env="uma", size=10), 28001, "upstream")
    ep = run.ep
    plans = [baseline(ep, name, grid[0]) for name, grid in BASELINES.items()]
    checked = 0
    for plan in plans:
        if plan.rlf == 0:
            last = run.latest_ingress(np.array([plan.ho]), np.array([plan.resume]))[0]
            np.testing.assert_array_equal(ep.ingress(plan) <= last, run.solo_met(plan))
            checked += 1
    assert checked > 0
    for w, oracle in enumerate(run.oracle(plans, 4)):
        assert oracle is not None and oracle.rlf == 0
        assert all(run.score(oracle)[w].met >= run.score(p)[w].met for p in plans if p.rlf == 0)


def test_slot_source_only_reduces_to_m10_and_matches_control():
    run = Evaluation(Cell(env="uma"), 18001, "slot")
    ep = run.ep
    control = replace(ep.control(), target_out=ep.stop, target_back=ep.stop, rlf=0)
    original = Episode.build(ep.scenario, ep.seed, trace=run.slot_layout[1][0][2])
    result = original.run(run.spec, incumbent=run.spec)
    packets, _ = generate(ep.scenario, ep.seed)
    met = np.ones(len(ep.releases), dtype=bool)
    for packet in packets:
        if packet.ue == 0:
            met[packet.frame] &= result.completed.get(packet.id, ep.stop) <= packet.deadline
    twin, _ = run.slot_met(control)
    np.testing.assert_array_equal(met, twin)
    one = run.score(control)
    two = run.score(replace(control))
    assert [a.met - b.met for a, b in zip(one, two, strict=True)] == [0, 0]


def test_anchor_and_bitrate_do_not_change_with_controller_or_cadence():
    cell = Cell(env="uma")
    slow = EpisodeInputs(cell, 18001)
    fast = EpisodeInputs(replace(cell, fps=90), 18001)
    assert slow.anchor == fast.anchor
    assert slow.delta[slow.anchor] > 4 >= slow.delta[slow.anchor-1]
    for key in ("frame_mean", "rival_frame_mean"):
        assert getattr(slow.traffic, key)*60 == pytest.approx(getattr(fast.traffic, key)*90, abs=90)
    for arm, options in BASELINES.items():
        for knobs in options:
            p = baseline(fast, arm, knobs)
            assert p.end_break + 200/SLOT_MS < fast.ends[-1]
            assert p.resume + 200/SLOT_MS < fast.ends[-1]


def test_missing_a3_is_distinct_and_horizon_contains_full_dirty_rounds():
    from p3m.migration import slots
    from p3m.mobility import CAP_MS

    assert first_a3(np.array([0.] * 12), 3, 0, 0, 11, 1) is None
    cell = Cell(size=50, dynamic=.2, bw=1, overhead=10, reestablish=200,
                t310=200, interruption=50, env="uma")
    ep = EpisodeInputs(cell, 28000)
    assert ep.maximum_commit-ep.anchor >= slots(CAP_MS+400+160, SLOT_MS)
    assert ep.rlf_watch+ep.recovery+slots(200, SLOT_MS) < ep.ends[-1]
    start = ep.anchor
    before_snapshot = start+slots(400, SLOT_MS)-1
    plan = ep.plan(ep.anchor, start, before_snapshot)
    assert plan.end_break+slots(200, SLOT_MS) < ep.ends[-1]


def test_radio_safety_and_deferred_edge_commit_known_case():
    from p3m.readiness import controller

    ep = EpisodeInputs(Cell(size=50, dynamic=.2, env="uma", interruption=20), 28001)
    ep.hint = ep.anchor + 1
    ep.slow = ep.slow.copy()
    ep.slow[0, ep.anchor] = ep.cell.qout - 1
    assert ep.fail_a > ep.anchor
    immediate = controller(ep, "M1", (0, 8, 40, 0))
    deferred = controller(ep, "M_SAFE", (0, 8, 40, 2))
    assert immediate.reason == deferred.reason == "radio_safety"
    assert immediate.ho == deferred.ho == immediate.commit == ep.anchor
    assert immediate.end_break - immediate.commit == 810
    assert deferred.commit > deferred.ho
    assert deferred.end_break-deferred.commit < immediate.end_break-immediate.commit


def test_frame_rule_uses_only_releases_observable_at_execution():
    from p3m.readiness import controller

    cell = Cell(size=10, env="uma", burst=2)
    ep = EpisodeInputs(cell, 28001)
    knobs = (0, 16, 200, 0)
    planned = controller(ep, "M2", knobs)
    prefix = EpisodeInputs(cell, 28001)
    prefix.releases = prefix.releases[prefix.releases <= planned.ho]
    assert controller(prefix, "M2", knobs) == planned
    assert planned.rlf == 0 or planned.ho == ep.fail_a


def test_matched_preparation_reduces_to_static_hint_when_already_started():
    from p3m.readiness import controller

    ep = EpisodeInputs(Cell(size=2.3, env="uma", lead=200, accuracy=1), 28000)
    assert ep.hint <= ep.anchor
    knobs = BASELINES["B3"][0]
    assert controller(ep, "B3A", knobs) == baseline(ep, "B3", knobs)


def test_forced_source_failure_keeps_rlf_and_reestablishment_cost():
    from p3m.readiness import controller

    ep = EpisodeInputs(Cell(size=50, env="uma"), 28000)
    ep.fail_a = ep.anchor - 4
    ep._intervals.clear()
    plan = controller(ep, "M1", (0, 16, 200, 0))
    assert plan.reason == "rf_recovery"
    assert plan.ho == ep.fail_a
    assert plan.resume == plan.ho + ep.recovery
    assert plan.rlf >= 1


def test_static_wait_sensitivity_executes_from_the_immutable_anchor():
    ep = EpisodeInputs(Cell(env="uma"), 28001)
    plan = baseline(ep, "B2", (3, 160, 2), fixed_wait=True)
    assert plan.ho == min(ep.anchor + 320, ep.fail_a)
    assert plan.reason in ("static_wait", "rf_recovery")
    assert plan.commit >= plan.ho

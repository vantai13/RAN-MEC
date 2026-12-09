"""M3 regression tests on the original slot engine and authorized train seeds."""

from dataclasses import asdict
from fractions import Fraction
import json

import numpy as np
import pytest

from p3m.coupling import Evaluation
from p3m.hedge import hedged_plan
from p3m.ladder import arm_plan, cell_for, round_overhead
from p3m.ladder_link import arrivals, input_reservations, state_reservations
from p3m.mobility import SLOT_MS
from runs.hedge_replay import audit_prefix, score_metrics
from runs.hedge_score import FALLBACKS, base_choices, hedge_menu, rank
from runs.ladder import PILOT_CELLS


@pytest.mark.parametrize("arm,knobs", [("L4", (3, 0)), ("L5", (3, 0, 10))])
def test_correct_branch_is_serialized_identically(arm, knobs):
    evaluation = Evaluation(PILOT_CELLS[0], 18000, "slot")
    ep = evaluation.ep
    baseline = evaluation.score(arm_plan(ep, "L1", (3, 0), True))
    base = arm_plan(ep, arm, knobs, True)
    expected = json.dumps((asdict(base), score_metrics(evaluation, baseline, base)))
    for fallback in FALLBACKS:
        plan = hedged_plan(ep, arm, knobs, fallback, True)
        assert json.dumps((asdict(plan), score_metrics(evaluation, baseline, plan))) == expected


def test_l4_wrong_branch_matches_published_suffix_scores_and_adds_prefix_bytes():
    evaluation = Evaluation(PILOT_CELLS[0], 18000, "slot")
    ep = evaluation.ep
    knobs = (3, 0)
    base = arm_plan(ep, "L4", knobs, False)
    assert base.wrong_mb > 0
    assert hedged_plan(ep, "L4", knobs, "cold", False) == base
    reference = evaluation.score(arm_plan(ep, "L1", knobs, False))
    for fallback, arm, options in [("stay", "L0", knobs),
                                   *((f"pre{r}", "L2", (*knobs, r)) for r in (1, 2, 3))]:
        plan = hedged_plan(ep, "L4", knobs, fallback, False)
        control = arm_plan(ep, arm, options, False)
        audit_prefix(base, plan)
        assert np.array_equal(arrivals(ep, plan, details=True)[0], arrivals(ep, control, details=True)[0])
        assert evaluation.score(plan) == evaluation.score(control)
        for observed, original in zip(score_metrics(evaluation, reference, plan),
                                      score_metrics(evaluation, reference, control), strict=True):
            assert observed["inter_edge_mb"] == pytest.approx(original["inter_edge_mb"] + base.wrong_mb)
        if fallback != "stay":
            assert plan.copy_start == base.ho
            assert plan.state_transfers[-2][0] >= base.ho + round_overhead(ep) // 2
            assert plan.commit > plan.ho


def test_l5_preserves_archive_input_and_checkpoint_before_true_target_copy():
    evaluation = Evaluation(PILOT_CELLS[0], 18000, "slot")
    ep = evaluation.ep
    knobs = (3, 0, 10)
    base = arm_plan(ep, "L5", knobs, False)
    assert base.resync.wrong_archive_mb > 0
    assert base.resync.wrong_replay_mb > 0
    plan = hedged_plan(ep, "L5", knobs, "pre2", False)
    audit_prefix(base, plan)
    capacity = round(ep.cell.bw * SLOT_MS * 125_000)
    for p in (base, plan):
        assert np.all(state_reservations(p, capacity, ep.stop) + input_reservations(p, ep.stop) <= capacity)
    assert plan.early_freeze[1] < plan.ho <= plan.copy_start < plan.commit < plan.end_break
    baseline = evaluation.score(arm_plan(ep, "L1", knobs[:2], False))
    for row in score_metrics(evaluation, baseline, plan):
        assert row["state_mb"] + row["replay_input_mb"] == pytest.approx(plan.copied_mb)
        assert row["archive_mb"] == pytest.approx(base.resync.wrong_archive_mb)
        assert row["early_freeze_ms"] > 0 and row["service_freeze_ms"] > 0


def test_l5_waits_for_atomic_checkpoint_after_early_abort():
    cell = cell_for("carmap54", "uma", 60, 90, 20, 10,
                    lead=5, trace_class="misc", panel="hint_sweep")
    ep = Evaluation(cell, 18000, "slot").ep
    knobs = (3, 0, 3)
    base = arm_plan(ep, "L5", knobs, False)
    plan = hedged_plan(ep, "L5", knobs, "pre1", False)
    audit_prefix(base, plan)
    assert plan.early_freeze[0] < plan.ho < plan.early_freeze[1] == plan.copy_start
    assert plan.wrong_mb == 0
    assert plan.state_transfers[0][0] == plan.copy_start + round_overhead(ep) // 2


@pytest.mark.parametrize("arm,knobs", [("L4", (3, 0)), ("L5", (3, 0, 3))])
def test_missing_hint_has_no_branch_switch(arm, knobs):
    ep = Evaluation(PILOT_CELLS[0], 18000, "slot").ep
    ep.fail_a = 0  # Force RLF before the scheduled hint on both branches.
    for fallback in FALLBACKS:
        correct = hedged_plan(ep, arm, knobs, fallback, True)
        wrong = hedged_plan(ep, arm, knobs, fallback, False)
        assert correct.hint_slot is None
        assert correct == wrong


def test_exact_weighted_tuning_and_bounded_menu():
    keys = (("L4", (3, 0)), ("L4", (4, 0)), ("L5", (3, 0, 10)))
    rows = {}
    for i, branch in enumerate(("correct", "wrong")):
        rows[18000, branch, 200] = {
            key: {"met": frames, "rival_met": rival}
            for key, (frames, rival) in zip(keys, (((12, 1), (7, 2), (9, 0)),
                                                   ((2, 1), (7, 2), (9, 0)))[i], strict=True)
        }
    assert rank(keys[:2], rows, (18000,), Fraction(".9")) == keys[0]
    assert rank(keys[:2], rows, (18000,), Fraction(".5")) == keys[1]
    fig9 = base_choices(rows, keys, (18000,), Fraction(".929"))
    assert len(hedge_menu(fig9)) == 10

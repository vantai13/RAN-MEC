from dataclasses import asdict

import numpy as np

from m1_data import ELIGIBLE, MENU, PAIRS, PUB, REFERENCE, decision
from m1_selectors import FAMILIES, TRANSFER, Variant, predict, rank
from p3m.coupling import Evaluation
from p3m.ladder import arm_plan, cell_for
from runs.ladder import observations


def test_radio_menu_and_budget():
    assert len(PAIRS) == 24 and len(PUB) == 144 and len(ELIGIBLE) == 176
    assert sorted(map(len, MENU.values())) == [4] * 16 + [14] * 8
    assert sum(map(len, FAMILIES.values())) + len(TRANSFER) == 24


def test_hint_keeps_branch_and_later_a3_hidden():
    plan = {"ho": 50, "hint_slot": 10, "reason": "radio_event"}
    obs = {"hint": {"slot": 10, "serving_rsrp_dbm": -75, "hint_lead_ms": 100},
           "a3_entry": {"slot": 45, "serving_rsrp_dbm": -10},
           "rlf_forced": True, "realized_hint_lead_ms": 3}
    _, x = decision(obs, plan)
    obs["a3_entry"], obs["rlf_forced"], obs["realized_hint_lead_ms"] = None, False, 999
    assert decision(obs, plan) == (10, x)
    assert x["hint_lead_ms"] == 100 and x["rlf_at_handover"] is None
    assert x["serving_rsrp_dbm"] == -75 and x["a3_active"] == 0


def test_no_hint_uses_only_handover_sample_and_known_rlf():
    plan = {"ho": 50, "hint_slot": None, "reason": "rf_recovery"}
    obs = {"hint": None, "a3_entry": {"slot": 49, "serving_rsrp_dbm": -10}}
    _, prior = decision(obs, plan)
    assert prior["serving_rsrp_dbm"] is None and prior["a3_active"] is None
    assert prior["rlf_at_handover"] == 1 and prior["hint_lead_ms"] is None
    obs["handover"] = {"slot": 50, "serving_rsrp_dbm": -75, "hint_lead_ms": 100}
    assert decision(obs, plan)[1]["serving_rsrp_dbm"] == -75
    assert decision(obs, plan)[1]["hint_lead_ms"] is None


def test_precrop_future_interpolation_is_not_a_predictor():
    obs = {"hint": {"slot": -1, "serving_rsrp_dbm": -75, "a3_margin_db": 2}}
    plan = {"ho": 50, "hint_slot": -1, "reason": "radio_event"}
    assert decision(obs, plan)[1]["serving_rsrp_dbm"] is None
    assert decision(obs, plan)[1]["a3_margin_db"] == 2
    obs["causal_pre_crop"] = True
    assert decision(obs, plan)[1]["serving_rsrp_dbm"] == -75


def test_protected_tie_prefers_reference_and_static_uses_rivals():
    scores = np.array([[1000, 1000], [1000, 2000]])
    assert rank(scores, [0, 1]) == 1
    assert rank(scores, [0, 1], preferred=0) == 0


def test_fixed_rule_selects_by_train_bucket_and_falls_back_on_missing():
    train = np.array([[1], [2], [3], [4]])
    labels = np.zeros((4, 2, 2))
    labels[:, 1, 0] = (-2, -1, 1, 2)
    opt = np.array([0, 1])
    rule = Variant("rule", ("a3_margin_db",), 2)
    assert predict(rule, train, np.array([4]), labels, opt, 0) == 1
    assert predict(rule, train, np.array([1]), labels, opt, 0) == 0
    assert predict(rule, train, np.array([np.nan]), labels, opt, 0) == 0


def test_copied_simulator_emits_pre_action_hint():
    cell = cell_for("carmap54", "uma", 60, 90, 20, 10)
    evaluation = Evaluation(cell, 18000, "slot")
    pair = (3, 0)
    assert pair in REFERENCE
    plan = arm_plan(evaluation.ep, "L0", pair, True)
    sample = observations(evaluation.ep, plan, pair[0], include_handover=True)
    slot, features = decision(sample, asdict(plan))
    assert slot == plan.hint_slot < plan.ho
    assert features["link_queue_bytes"] == 0

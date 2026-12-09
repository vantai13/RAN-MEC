from collections import Counter
from dataclasses import replace

import pytest

from p3m.config import realized_xr_load
from p3m.frontier import evaluate
from p3m.metrics import score
from p3m.policies import Policy, RR, Spec, View
from p3m.radio import Radio
from p3m.sim import Episode
from p3m.traffic import Packet
from runs.e3 import edge_actions
from runs.e3_config import cells
from tests.test_v2_features import fixture


@pytest.mark.parametrize("clock", ("release", "arrival"))
def test_one_deadline_shared_with_pacing_control_and_oracle(monkeypatch, clock):
    monkeypatch.setattr("p3m.traffic.protected_source", lambda *args: [(2, 2, 0), (2, 2, 0)])
    base = fixture(xr=True, stop=6, competitors=0)
    traffic = replace(base.traffic, generator="G1", cutover=2, path_a=2, path_b=1, deadline=1, frame_mean=4)
    base = replace(base, traffic=traffic, deadline_clock=clock)
    cutover = Episode.build(base, 1)
    paced = dict(edge_actions(cutover))["pace-1x"]
    control = cutover.matching_control()
    deadline = 2 if clock == "release" else 3
    for arm in (cutover, paced, control):
        assert arm.frame_deadlines() == {(0, 0): deadline}
        rows = [score(arm, arm.run(RR))]
        evaluate(arm, rows, incumbent=RR, warm=arm.warmup())
        assert rows[0]["protected_offered"] == 1
        assert rows[0]["protected_met"] <= rows[0]["oracle_protected_at_own_competitor"]
    assert [p.arrival for p in paced.packets] == [3, 4]
    assert score(paced, paced.run(RR))["protected_met"] == 0
    assert score(cutover, cutover.run(RR))["protected_met"] == int(clock == "arrival")
    assert cutover.oracle_data()[0] == paced.oracle_data()[0]
    assert [p.arrival for p in control.packets] == [4, 4]


@pytest.mark.parametrize("gate", ("receiver", "expiry"))
def test_inherited_packet_arriving_at_four_cannot_change_slot_two_gate(gate):
    base = fixture(stop=8)
    base = replace(base, radio=Radio("LTE", 7), traffic=replace(base.traffic, generator="G1", cutover=2),
                   lending=replace(base.lending, minimum_start=2, end=8, threshold=0, reserve=0))
    protected = Packet(0, 0, 0, 9000, 2, 2, 7, "new")
    competitor = Packet(1, 1, 1, 9000, 2, 2, 7, "competitor")
    future = Packet(2, 2, 0, 9000, 1, 4, 5, "inherited")
    spec = replace(RR, loan=gate, loan_floor=.5)
    plain = Episode.build(base, 1, (protected, competitor)).run(spec)
    with_future = Episode.build(base, 1, (protected, competitor, future)).run(spec)
    assert plain.loan_enabled[0] == with_future.loan_enabled[0] == 2
    assert plain.grants[:4] == with_future.grants[:4]
    assert plain.expiry == with_future.expiry == 2


def test_receiver_waits_for_feedback_after_cutover():
    base = fixture(stop=7)
    base = replace(base, traffic=replace(base.traffic, generator="G1", cutover=2),
                   lending=replace(base.lending, minimum_start=0, end=7, threshold=0,
                                   feedback=2, expiry_fallback=False))
    packets = (Packet(0, 0, 0, 2, 1, 1, 6, "inherited"), Packet(1, 1, 0, 9000, 2, 2, 6, "new"))
    result = Episode.build(base, 1, packets).run(replace(RR, loan="receiver"))
    assert result.ack == result.loan_enabled[0] == 4


def test_exp_mean_uses_only_eligible_deadline_ues():
    base = fixture(competitors=4)
    cap = base.radio.capacities(28, 14)
    view = View(12, (300, 200, 0, 400, 700), (cap, cap, cap, cap, cap), (1,), (0,),
                frozenset({4}), (28,) * 5, ((),) * 5, (3, 7, 0, 10, 11), (True, True, True, False, True))
    policy = Policy(Spec("EXP", "EXP-rule"), base)
    assert policy.exp_mean(view, (0, 1, 3)) == 5
    assert policy.score(view, 0, {}) == policy.score(view, 0, {}, exp_mean=5)
    assert policy.score(view, 3, {}) == policy.score(replace(view, hol=(3, 7, 0, 0, 11)), 3, {})


def test_realized_overload_is_measured_from_source_bytes():
    base = fixture(xr=True, stop=9, t0=2)
    base = replace(base, traffic=replace(base.traffic, cutover=5, generator="none"))
    packets = (Packet(0, 0, 0, 250, 2, 4, 6, "inherited", 0),
               Packet(1, 1, 1, 150, 3, 4, 6, "competitor", 0),
               Packet(2, 2, 1, 50, 4, 4, None, "background"),
               Packet(3, 3, 0, 444, 5, 5, 6, "new", 1))
    control = Episode.build(base, 1, packets)
    load = realized_xr_load(control, 100, 1.2)
    assert load["pre_cutover_source_bytes"] == 450 and load["pre_cutover_xr_bytes"] == 400
    assert load["realized_pre_cutover_load"] == 1.5
    assert load["realized_xr_over_nominal"] is True


def test_e3_shards_mix_clocks_loads_and_regimes():
    jobs = list(cells())
    for i in range(8):
        shard = [j for j in jobs[i::8] if not j["harq"]]
        assert set(Counter(j["clock"] for j in shard).values()) == {756}
        assert set(Counter(j["load"] for j in shard).values()) == {189}
        assert set(Counter(j["regime"] for j in shard).values()) == {504}

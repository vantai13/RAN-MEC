from collections import Counter
from dataclasses import replace
import json
from pathlib import Path

import pytest

from p3m.channel import Channel
from p3m.config import old_scenario
from p3m.frontier import evaluate
from p3m.mechanisms import levels
from p3m.metrics import score
from p3m.oracle import Oracle, solve
from p3m.policies import Policy, RR, Spec, View
from p3m.radio import Radio
from p3m.sim import Episode
from p3m.traffic import Packet, protected_deliveries, protected_source
from runs.e3 import task
from runs.e3_config import REGIMES, scenario_for


def fixture(*, xr=False, stop=5, t0=0, competitors=1):
    base = old_scenario()
    return replace(base, radio=Radio("LTE", 1), channel=Channel("fixed", (28,) * (competitors + 1)),
                   traffic=replace(base.traffic, mode="xr" if xr else "old", competitors=competitors),
                   t0=t0, stop=stop, score_start=0, score_end=stop)


def test_frontier_epsilon_and_window():
    s = fixture()
    cap = s.radio.capacities(28, 14)[1]
    packets = (Packet(0, 0, 0, cap, 0, 0, 0, "new"),
               Packet(1, 1, 1, cap, 0, 0, 0, "competitor"),
               Packet(2, 2, 0, cap, 0, 0, s.stop, "new"))
    e = Episode.build(s, 7, packets)
    assert e.score_ids == {0, 1}
    model = Oracle(packets, s.radio, e.trace, 0, s.stop)
    assert model.solve().bound == 1
    assert model.solve(competitor_min=0).bound == 1
    assert model.solve(competitor_min=1).bound == 0
    assert model.solve(competitor_min=2).mode == "infeasible"
    assert model.solve(competitor_min=1, relaxation=True).mode == "LP"
    rows = [score(e, e.run(replace(RR, weight=w))) for w in (0.5, 1.0, 2.0)]
    evaluate(e, rows, incumbent=RR, warm=e.warmup())
    assert all(r["protected_met"] <= r["oracle_protected_at_own_competitor"] for r in rows)


def test_remaining_bytes_and_completion_before_t0():
    s = fixture(t0=1, competitors=0)
    cap = s.radio.capacities(28, 14)[1]
    packets = (Packet(0, 0, 0, 1, 0, 0, 0, "new"),
               Packet(1, 1, 0, cap, 0, 0, 1, "new"))
    e = Episode.build(s, 2, packets)
    pending, groups, done, _ = e.oracle_data()
    assert done == (1, 0)
    assert [(p.logical, p.size, p.arrival) for p in pending] == [(1, 1, 1)]
    assert solve(pending, s.radio, e.trace, 1, s.stop, required=groups).bound == 1


def test_frame_all_required_and_logical_duplications():
    s = fixture(xr=True, competitors=0)
    cap = s.radio.capacities(28, 14)[1]
    packets = (Packet(0, 0, 0, cap, 0, 0, 0, "new", 1),
               Packet(1, 0, 0, cap, 0, 0, 0, "new", 1),
               Packet(2, 1, 0, cap, 0, 0, 0, "new", 1),
               Packet(3, 2, 0, cap, 3, 3, 3, "new", 2))
    e = Episode.build(s, 7, packets)
    row = score(e, e.run(RR))
    assert (row["protected_met"], row["protected_offered"]) == (1, 2)
    assert (row["protected_packets_met"], row["protected_packets_offered"]) == (2, 3)
    data, required, _, _ = e.oracle_data()
    assert solve(data, s.radio, e.trace, 0, s.stop, frames=True, required=required).bound == 1
    assert solve(data, s.radio, e.trace, 0, s.stop, frames=False).bound == 2
    omitted = Episode.build(s, 7, packets, omitted={3})
    data, required, _, _ = omitted.oracle_data()
    assert solve(data, s.radio, e.trace, 0, s.stop, frames=True, required=required).bound == 0


def test_whole_frame_discard_catches_future_segment():
    s = fixture(xr=True, competitors=0)
    packets = (Packet(0, 0, 0, 99999, 0, 0, 1, "new", 1),
               Packet(1, 1, 0, 1, 0, 1, 1, "new", 1))
    e = Episode.build(s, 7, packets)
    for method in ("EDF-drop", "shed"):
        out = e.run(Spec(method, method))
        assert out.dropped == {0: (0, "policy"), 1: (1, "policy-frame")}


def scenario(generator="G1", **changes):
    job = dict(regime=REGIMES[0], generator=generator, competitors=1, load=.5,
               clock="release", axis=None, magnitude=None, harq=False)
    return scenario_for(job | changes)


def test_matched_controls_and_information():
    s = scenario("G1")
    control = replace(s, traffic=replace(s.traffic, generator="none"))
    identical = replace(s, traffic=replace(s.traffic, path_b=s.traffic.path_a))
    a, b = Episode.build(control, 123), Episode.build(identical, 123)
    assert a.trace == b.trace and a.packets == b.packets
    assert a.run(RR) == b.run(RR)
    assert a.run(Spec("lend", "RR", loan="fixed")) == a.run(RR)
    horizon = Spec("PLAN", "MPC", signal_delay=3, plan_error=.25, forecast="mean")
    policy = Policy(horizon, s)
    plan = policy.forecast_arrivals(b.packets, b.omitted, 123)
    assert plan == policy.forecast_arrivals(b.packets, b.omitted, 123)
    assert plan and all(p.ue == 0 and p.kind == "new" and p.arrival >= p.release for p in plan)
    assert plan != Policy(replace(horizon, plan_error=0), s).forecast_arrivals(b.packets, b.omitted, 123)


def test_g5_and_g6():
    from random import Random

    s = scenario("G5")
    t = s.traffic
    reference = protected_source(replace(t, generator="none"), s.radio.slot_ms, Random(9))
    reset = protected_source(t, s.radio.slot_ms, Random(9))
    frames = []
    for source in (reference, reset):
        sizes = Counter()
        for _, size, frame in source:
            sizes[frame] += size
        frames.append(sizes)
    changed = [k for k in frames[0] if frames[0][k] != frames[1][k]]
    assert changed == [next(frame for ts, _, frame in reference if ts >= t.cutover)]
    assert frames[1][changed[0]] == round(frames[0][changed[0]] * levels("g5_intra_ratio")[0])
    assert max(size for _, size, _ in reset) <= t.packet_max

    s = scenario("G6")
    t = replace(s.traffic, cutover=5, path_a=5, path_b=1, hold_flush=2)
    source = [(3, 10, 0), (4, 10, 1), (5, 10, 2), (6, 10, 3), (12, 10, 4)]
    rows = list(protected_deliveries(t, source, s.radio.slot_ms))
    assert [row[2] for row in rows] == [8, 9, 10, 10, 13]


def test_arrival_deadline_and_pacing_oracle():
    s = scenario("G1", clock="arrival")
    e = Episode.build(s, 11)
    paced = Episode.build(replace(s, traffic=replace(s.traffic, pace=1)), 11, trace=e.trace)
    original, _, _, _ = e.oracle_data()
    unpaced, _, _, _ = paced.oracle_data()
    assert e.score_ids == paced.score_ids and original == unpaced
    assert all(p.deadline == p.arrival + s.traffic.deadline - 1 for p in e.packets if p.ue == 0)
    fresh = [p for p in paced.packets if p.kind == "new"]
    assert any(p.arrival > e.packets[p.id].arrival for p in fresh)


def test_hol_pdcp_and_weighted_priorities():
    s = fixture(stop=4)
    caps = s.radio.capacities(28, 14)
    view = View(3, (100, 100), (caps, caps), (1,), (0,), frozenset(), (28, 28), ((), ()), (3, 1))
    for method in ("M-LWDF", "EXP-rule"):
        policy = Policy(Spec(method, method), s)
        assert policy.score(view, 0, {}) > policy.score(view, 1, {})
    spec = Spec("mw", "MW", weight=.5)
    assert Policy(spec, s).score(view, 0, {}) < Policy(spec, s).score(view, 1, {})
    outage = replace(s, channel=Channel("fixed", (-1, -1)))
    packet = Packet(0, 0, 0, 10, 0, 0, 3, "new")
    r = Episode.build(outage, 11, (packet,)).run(replace(RR, discard_timer=2))
    assert r.dropped == {0: (2, "pdcp-timer")}


def test_harq_on_bound_and_retry_cap():
    s = fixture(competitors=0)
    s = replace(s, radio=Radio("NR", 6, (14, 0, 14, 0, 14)), harq=True, bler=1.0,
                harq_delay=1, harq_processing=1, harq_retries=1,
                channel=Channel("trace", (), ((25,), (25,), (0,), (0,), (25,))))
    p = Packet(0, 0, 0, 100, 0, 0, 4, "new")
    e = Episode.build(s, 12, (p,))
    output = e.run(RR, log=True)
    assert output.dropped == {0: (2, "harq-exhausted")}
    rows = [score(e, output)]
    evaluate(e, rows, incumbent=RR, warm=e.warmup())
    assert e.harq_bound_rates()[0][0] == 0
    assert rows[0]["oracle_protected_at_own_competitor"] >= rows[0]["protected_met"]


def test_atomic_resume(tmp_path, monkeypatch):
    import runs.e3 as runner

    job = dict(regime="test", generator="G5")
    calls = []
    def completed(job, pilot):
        calls.append(job)
        train, test = runner.PILOT_SEEDS[:1], runner.PILOT_SEEDS[1:]
        policy = {name + suffix: 1 for name in ("protected", "competitor", "cell")
                  for suffix in ("_met", "_offered")}
        episodes = [dict(seed=seed, split=split, by_policy={"p": policy},
                         oracle={1: {"protected_bound": 1, "mode": "MILP"}}, realized_pre_cutover_load=0.8,
                         realized_xr_over_nominal=False, frame_losses={"p": []})
                    for split, cohort in (("train", train), ("test", test)) for seed in cohort]
        sides = ("control", "cutover")
        return dict(job=job, pilot=pilot, cpu_seconds=1, wall_seconds=1, regime_configuration={"synthetic": True},
                    oracle_capacity_model="continuous-prb", train_seeds=train, test_seeds=test,
                    cases=dict.fromkeys(sides, episodes), frontiers=dict.fromkeys(sides, [policy]),
                    frozen_training_choices=dict.fromkeys(sides, [{}, {}]),
                    headroom_without_comparisons=dict.fromkeys(runner.LEVELS, len(runner.FLOORS)),
                    headroom={level: {str(floor): dict(equal_competitor_pairs=0, unmatched_pairs=1,
                                                       model_oracle_cutover_specific_pp=None)
                                      for floor in runner.FLOORS} for level in runner.LEVELS})

    monkeypatch.setattr(runner, "one_cell", completed)
    assert task((job, tmp_path, "hash", True))[2] == "complete"
    assert task((job, tmp_path, "hash", True))[2] == "resume"
    assert calls == [job]
    checkpoint, = Path(tmp_path).glob("*.json")
    row = json.loads(checkpoint.read_text())
    row["environment"]["scipy"] = "different"
    checkpoint.write_text(json.dumps(row))
    with pytest.raises(ValueError, match="Incomplete or incompatible"):
        task((job, tmp_path, "hash", True))


def test_lend_priority_can_change_a_buffer_aware_grant():
    from p3m.config import old_scenario

    s = old_scenario()
    base = Episode.build(s, 18)
    policy = Spec("lend", "RR", loan="fixed", start=332)
    strict = base.run(policy)
    priority = base.run(replace(policy, loan_floor=0.5))
    assert not strict.loans
    assert priority.loans and priority.grants != strict.grants
    assert all(sum(prbs) <= s.radio.prbs for _, prbs, *_ in priority.grants)


def test_highs_solution_limit_uses_labeled_bound(monkeypatch):
    import p3m.oracle as oracle

    s = fixture(competitors=0)
    e = Episode.build(s, 19, (Packet(0, 0, 0, 1, 0, 0, 0, "new"),))
    monkeypatch.setattr(oracle, "milp", lambda *a, **kw: type(
        "Outcome", (), {"status": 4, "message": "HiGHS Status 16: Solution limit reached", "x": None})())
    result = solve(e.packets, s.radio, e.trace, 0, s.stop)
    assert (result.bound, result.mode) == (1, "LP")


def test_harq_spends_attempt_on_downlink_during_full_cqi_outage():
    s = fixture(competitors=0, stop=4)
    s = replace(s, radio=Radio("NR", 1, (14, 0, 14, 14)), harq=True, bler=1.0,
                harq_delay=1, harq_processing=1, harq_retries=1,
                channel=Channel("trace", (), ((25,), (25,), (-1,), (25,))))
    p = Packet(0, 0, 0, 1, 0, 0, 3, "new")
    output = Episode.build(s, 12, (p,)).run(RR, log=True)
    assert output.dropped == {0: (2, "harq-exhausted")}
    assert output.grants[2][1] == (1,)


def test_solo_loss_diagnosis_respects_each_segments_availability():
    from p3m.metrics import frame_losses

    s = fixture(xr=True, competitors=0, stop=3)
    s = replace(s, radio=Radio("NR", 1, (14, 0, 14)))
    packets = (Packet(0, 0, 0, 1, 0, 0, 1, "new", 1),
               Packet(1, 1, 0, 2, 0, 1, 1, "new", 1))
    e = Episode.build(s, 14, packets)
    assert frame_losses(e, e.run(RR))[0]["reason"] == "solo-capacity"


def test_headroom_gate_requires_equal_achieved_competitor_share():
    from runs.e3 import LEVELS, summarize
    from runs.panel import FLOORS

    def record(c):
        row = dict(level="I1", weight=1, family="EDF", protected_met=0, protected_offered=1,
                   competitor_met=c, competitor_offered=4)
        frontier = {i: {"protected_bound": int(i < 2), "mode": "MILP"} for i in range(5)}
        return dict(seed=1, split="test", by_policy={"EDF": row}, oracle=frontier)

    selection = ({level: {str(f): "EDF" for f in FLOORS} for level in LEVELS},
                 {"I1 / EDF / 1": "EDF"})
    _, gaps = summarize({"cutover": [record(2)], "control": [record(3)]},
                        {"cutover": selection, "control": selection})
    low = gaps["I1"]["0"]
    assert low["floor_pairs"] == 1 and low["equal_competitor_pairs"] == 0
    assert low["model_oracle_cutover_specific_pp"] is None
    _, gaps = summarize({"cutover": [record(2)], "control": [record(2)]},
                        {"cutover": selection, "control": selection})
    low = gaps["I1"]["0"]
    assert low["equal_competitor_pairs"] == 1 and low["model_oracle_cutover_specific_pp"] == 0


def test_edge_dedup_rebuilds_physical_ids_in_the_shared_warmup():
    from runs.e3 import append_edge, append_panel, edge_actions

    s = scenario("G2")
    s = replace(s, traffic=replace(s.traffic, overlap=45))
    episode = Episode.build(s, 123)
    dedup = dict(edge_actions(episode))["dedup"]
    assert next(p for p in episode.packets if p.ue == 1).id != next(p for p in dedup.packets if p.ue == 1).id
    raw = {"warm": episode.warmup(), "by_policy": {}}
    append_panel(raw, episode, [("RR", RR)])
    append_edge(raw, episode, ["RR"], {"RR": ("RR", RR)})
    res = score(dedup, dedup.run(RR))
    assert all(raw["by_policy"]["E/dedup/RR"][key] == value for key, value in res.items())


def test_plan_visibility_starts_after_signaling_delay(monkeypatch):
    received = []

    def capture(self, view, announced):
        received.append((view.t, tuple(p.id for p in announced)))

    monkeypatch.setattr(Policy, "update_plan", capture)
    s = fixture(stop=6, competitors=0)
    s = replace(s, traffic=replace(s.traffic, generator="G1", cutover=1))
    packet = Packet(0, 0, 0, 24, 1, 4, 5, "new")
    plan = Spec("plan", "MPC", signal_delay=2)
    Episode.build(s, 73, (packet,)).run(plan)
    assert received == [(0, ()), (1, ()), (2, ()), (3, (0,)), (4, (0,)), (5, (0,))]
    received.clear()
    Episode.build(s, 73, (packet,)).run(replace(plan, uses_plan=False))
    assert all(not ids for _, ids in received)


def test_e3_regimes_and_training_split():
    from runs.e3_config import E3_TEST, E3_TRAIN, PILOT_SEEDS, cells

    expected = [(106, 5, False), (273, 10, False), (217, 10, True)]
    for regime, (prbs, pattern_slots, los) in zip(REGIMES, expected, strict=True):
        s = scenario("G1", regime=regime)
        assert s.radio.prbs == prbs and len(s.radio.tdd) == pattern_slots and s.channel.fixed_los == los
        assert s.radio.slot_ms == 0.5 and not s.harq
    assert set(E3_TEST).isdisjoint(E3_TRAIN) and not set(PILOT_SEEDS).intersection((*E3_TEST, *E3_TRAIN))
    assert len(E3_TRAIN) == len(E3_TEST) == 20
    jobs = list(cells())
    assert len({tuple(sorted(job.items())) for job in jobs}) == len(jobs)
    assert sum(job["harq"] for job in jobs) == 36

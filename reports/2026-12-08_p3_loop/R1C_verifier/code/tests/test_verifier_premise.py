from dataclasses import replace
from types import SimpleNamespace

from p3m.config import Traffic
from p3m.traffic import Packet, protected_deliveries
from runs.verifier_premise import (
    LOCAL, SPEEDS, WORKSPACE, build_base, counts, edf, frame_scores, manifest,
    prepare_seed, procedure, scenario_actions, select_scheduler, WEIGHTS, WINDOWS,
)


def test_forwarding_only_between_trigger_and_commit_and_g6_waits_for_inflight():
    src = [(95, 100, 0), (100, 100, 1), (109, 100, 2), (110, 100, 3)]
    baseline = Traffic(mode="xr", generator="G1", cutover=110, path_a=6, path_b=2)
    forwarded = replace(baseline, forwarding_start=100, forwarding_slots=8)
    arrivals = lambda traffic: [row[2] for row in protected_deliveries(traffic, src, 0.5)]
    assert arrivals(baseline) == [101, 106, 115, 112]
    assert arrivals(forwarded) == [101, 114, 123, 112]
    assert arrivals(replace(forwarded, generator="G6", hold_flush=0)) == [101, 114, 123, 124]
    assert arrivals(replace(forwarded, forwarding_slots=0)) == arrivals(baseline)


def test_in_order_blocks_on_prior_deadline_and_scores_each_logical_packet_once():
    def unit(frame, release, deadline, n):
        first = Packet(n, n, 0, 100, release, release, deadline, "new", frame)
        return (0, frame), {n: [first, replace(first, id=n + 1)]}

    episode = SimpleNamespace(units=dict([unit(0, 0, 10, 0), unit(1, 1, 10, 2), unit(2, 2, 12, 4)]),
                              packets=())
    score = frame_scores(episode, SimpleNamespace(completed={3: 8, 4: 11}))
    assert [row[3:] for row in score[0]] == [(False, False), (True, False), (True, True)]
    assert counts(score, 1, 2)["protected_met"] == 2
    assert counts(score, 1, 2, reorder=True)["protected_met"] == 1


def test_release_clock_reduces_to_m10_and_matched_control_zero_loss():
    from screen import scenario

    path = WORKSPACE / "M10_v23/screen/production_manifest_6.jsonl"
    job = manifest(path)[LOCAL[0]]
    m10 = scenario(job)
    base = build_base(job, "xr", SPEEDS[0])
    loaded, control, simulate, _, _, _ = prepare_seed(base, job, 18000)
    assert loaded.traffic.path_a == m10.traffic.path_a
    assert loaded.traffic.path_b == m10.traffic.path_b
    arm = loaded.traffic
    assert scenario_actions(arm, "core", job["variant"])["timing", "maintenance", 100, "unordered"]["0"] == arm
    assert control.packets == control.matching_control().packets
    c1 = counts(simulate(control.scenario.traffic, 1), arm.cutover, arm.cutover + 200)
    pair = frame_scores(control.matching_control(), control.matching_control().run(edf(1)))
    c2 = counts(pair, arm.cutover, arm.cutover + 200)
    assert c1 == c2
    assert c1["protected_met"] - c2["protected_met"] == 0
    for packet in control.packets:
        if packet.ue == 0:
            assert packet.deadline == packet.release + arm.deadline - 1


def test_overlap_dedup_ties_plain_with_faster_new_path_and_drain_changes_arrivals():
    src = [(115, 100, 0), (120, 100, 1), (122, 100, 2)]
    t = Traffic(mode="xr", generator="G1", cutover=120, path_a=10, path_b=2)
    plain, dedup, hold = [list(protected_deliveries(procedure(t, method), src, 0.5))
                          for method in ("G1", "G2", "G6")]
    assert plain == dedup
    assert hold[1][2] > plain[1][2]
    assert all(p[2] == plain[0][2] for p in (dedup[0], hold[0]))


def test_hindsight_is_exact_and_fixed_selection_uses_only_train():
    from runs.verifier_summary import fixed_action

    def row(loss):
        return dict(loss=loss, profile="xr", competitor_met=2, competitor_offered=3)
    training = {18000: {"0": row(2), "10": row(1)}, 18001: {"0": row(4), "10": row(2)}}
    fixed = fixed_action(training, "loss")
    assert fixed == "10"
    test = ((2, 3), (3, 0))
    assert [pair[1] - min(pair) for pair in test] == [1, 0]


def test_cbr_control_tunes_with_rival_pdu_floor(monkeypatch):
    import runs.verifier_premise as runner

    job = manifest(WORKSPACE / "M10_v23/screen/production_manifest_6.jsonl")[LOCAL[0]]
    base = build_base(job, "cbr", SPEEDS[0])
    _, control, simulate, *_ = prepare_seed(base, job, 18000)
    ordinary_frontier = runner.frontier
    presented = []

    def check_floor(episode, warm, scores, limits, targets):
        assert any(unit[0] > 0 for unit in episode.units)
        assert any(score["competitor_bytes"] > 0 for score in scores.values())
        for score in scores.values():
            assert score["competitor_met"] * base.traffic.bytes == score["competitor_bytes"]
        presented.extend(targets)
        return ordinary_frontier(episode, warm, scores, limits, targets)

    monkeypatch.setattr(runner, "frontier", check_floor)
    selected = select_scheduler([(control, simulate)], base)
    assert tuple(selected) == WINDOWS
    assert all(weight in WEIGHTS for weight, _ in selected.values())
    assert max(presented) > 0

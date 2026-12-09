from dataclasses import replace

from p3m.channel import Channel
from p3m.config import Bridge, Scenario, Traffic
from p3m.metrics import on_time
from p3m.policies import Spec
from p3m.radio import Radio
from p3m.sim import Episode
from p3m.traffic import Packet, _bridge_paths, generate, scheduler_deadline


def fixture(**kwargs):
    traffic = Traffic(mode="xr", generator="G1", first=0, cutover=10, path_a=3, path_b=3,
                      offered_start=0, offered_stop=45, competitor_stop=45, deadline=7,
                      competitors=1, competitor_profile="xr", competitor_path=3, fps=100,
                      frame_mean=30, frame_sd=0, packet_max=15)
    return Scenario(Radio("LTE", 5), Channel("fixed", (15, 15)),
                    replace(traffic, **kwargs), t0=0, score_start=0, score_end=45, stop=57)


def test_nominal_delay_reduces_both_clocks_to_m10_and_keeps_scoring_identical():
    s = fixture()
    before = Episode.build(s, 12)
    after = Episode.build(replace(s, bridge=Bridge(cn=3)), 12)
    assert {p.ue for p in after.packets} == {0, 1}
    for old, new in zip(before.packets, after.packets, strict=True):
        assert old.deadline == new.deadline == scheduler_deadline(new)
        assert old == replace(new, ingress=None, gnb_deadline=None)
    spec = Spec("EDF-drop", "EDF-drop")
    assert before.run(spec).completed == after.run(spec).completed


def test_one_frame_two_clocks_and_gnb_discard_uses_scheduler_clock():
    s = replace(fixture(), bridge=Bridge(cn=3))
    # At slot 12 the mixed-clock gNB still sends the packet, while the app
    # deadline (slot 9) has already passed.
    p = Packet(0, 0, 0, 15, 3, 12, 9, "new", 0, 15, 12)
    spec = Spec("EDF", "EDF")
    s0 = Episode.build(s, 12, (p,)).run(spec)
    assert s0.completed == {0: 12} and not on_time(p, s0.completed)
    s2 = Episode.build(replace(s, bridge=Bridge(cn=3, tag=True)), 12,
                       (replace(p, gnb_deadline=9),)).run(spec)
    assert s2.completed == {}
    assert s2.dropped[0] == (12, "gnb-deadline")


def test_matched_control_identities_use_release_clock_and_one_common_trace():
    s = replace(fixture(generator="none", path_b=5), bridge=Bridge(cn=3))
    control = Episode.build(s, 12)
    matched = control.matching_control()
    spec = Spec("shed", "shed")
    assert control.trace == matched.trace and control.score_ids == matched.score_ids
    assert control.run(spec) == matched.run(spec)


def test_protected_pdu_set_anchors_to_first_actual_ingress_rivals_have_two_clocks():
    s = fixture(pace=1, path_a=4, path_b=1, competitor_path=2)
    output, _ = generate(replace(s, bridge=Bridge(cn=3)), 12)
    pdu_sets = {}
    for p in output:
        pdu_sets.setdefault((p.ue, p.frame), []).append(p)
    assert any(min(p.arrival for p in ps) != max(p.arrival for p in ps)
               for (ue, _), ps in pdu_sets.items() if not ue)
    for ps in pdu_sets.values():
        ingress = min(p.arrival for p in ps)
        assert {p.ingress for p in ps} == {ingress}
        assert {scheduler_deadline(p) for p in ps} == {ingress + 3}
        assert {p.deadline for p in ps} == {ps[0].release + 6}


def test_stale_edge_and_gate_apply_to_a_whole_held_frame_with_strict_threshold():
    s = fixture(generator="G4", cutover=20, old_frame_cap=2, hold_slots=10, old_frame_fps=500)
    source = [(12, 15, 0), (12, 15, 0), (17, 15, 1), (17, 15, 1), (21, 15, 2)]

    def arrivals(scenario):
        return [row[2] for row in _bridge_paths(scenario, source)]

    assert arrivals(replace(s, bridge=Bridge(3))) == [23, 23, 25, 25, 24]
    stale = replace(s, traffic=replace(s.traffic, stale_edge=True), bridge=Bridge(3))
    assert arrivals(stale) == [None, None, 25, 25, 24]
    assert arrivals(replace(s, bridge=Bridge(3, min_budget=2))) == arrivals(stale)
    assert arrivals(replace(s, bridge=Bridge(3, tag=True, min_budget=3))) == [None, None, None, None, 24]


def test_static_cutover_reduction_uses_frame_ingress_and_is_absent_in_control():
    scene = replace(fixture(), bridge=Bridge(cn=3, window=4, extra_offset=2))
    control = replace(scene, traffic=replace(scene.traffic, generator="none"))
    for branch in (scene, control):
        packets, _ = generate(branch, 12)
        assert {p.ingress for p in packets if p.frame is not None} & set(range(10, 14))
        for p in packets:
            if p.deadline is not None:
                in_window = branch == scene and 10 <= p.ingress < 14
                assert scheduler_deadline(p) == p.deadline - 2 * in_window


def test_early_hold_can_invert_g6_ingress_order_without_advancing_path_arrival():
    s = fixture(generator="G6", cutover=20, path_a=6, path_b=1, hold_flush=10)
    source = [(19, 15, 0), (20, 15, 1), (29, 15, 2)]
    arrivals = lambda bridge: [row[2] for row in _bridge_paths(replace(s, bridge=bridge), source)]
    assert arrivals(Bridge(1)) == [25, 31, 31]
    assert arrivals(Bridge(1, hold_budget=6)) == [25, 22, 31]
    assert arrivals(Bridge(1, hold_budget=8)) == [25, 21, 30]


def test_gnb_ingress_gate_preserves_physical_arrival_and_mixed_scheduling_deadline():
    s = replace(fixture(), bridge=Bridge(cn=3, ingress_budget=1))
    expired = Packet(0, 0, 0, 15, 3, 12, 9, "new", 0, 15, 12)
    live = Packet(1, 1, 0, 15, 7, 13, 13, "new", 1, 16, 13)
    spec = Spec("EDF", "EDF")
    ep = Episode.build(s, 12, (expired, live))
    run = ep.run(spec)
    assert ep.arrivals[12] == (expired,)
    assert run.dropped[0] == (12, "gnb-ingress-budget")
    assert run.completed == {1: 13}
    assert scheduler_deadline(live) == 16


def test_protected_only_tag_reduces_to_full_tag_when_rival_clock_is_calibrated():
    s = fixture(path_a=6, path_b=1, competitor_path=3)
    a = Episode.build(replace(s, bridge=Bridge(5, tag=True)), 12)
    b = Episode.build(replace(s, bridge=Bridge(5, tag=True, tag_rivals=False, rival_cn=3)), 12)
    assert a.packets == b.packets
    spec = Spec("EDF-drop", "EDF-drop", drop_margin=530)
    assert a.run(spec) == b.run(spec)

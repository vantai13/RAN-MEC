from dataclasses import replace

from p3m.codec import (
    Arm, Encoder, Frame, Receiver, STRIPS, break_slots, change_span, link_map, score, simulate,
)
from p3m.policies import Spec, View
from p3m.sim import Episode
from p3m.traffic import Packet
from p3m.codec import CodecPolicy
from runs.e3_config import REGIMES
from runs.r2c import Cell, configuration, physical_grid, upper_bound


def example():
    return configuration(Cell(REGIMES[0], 0.9, 1, 60, 4, 60, 30), 38006)


def test_reference_loss_idr_and_progressive_recovery():
    rx = Receiver()
    reference = Frame(0, 0, 9, (0,), 100, 0, True, False, False)
    assert rx.settle(reference, True)
    assert not rx.settle(reference, False)
    assert not rx.settle(reference, True)
    half = replace(reference, strips=STRIPS // 2)
    assert not rx.settle(half, True)
    assert not rx.settle(half, False)
    assert not rx.settle(half, True)
    assert rx.settle(half, True)
    assert not rx.settle(replace(reference, reference=False), False)
    assert rx.settle(reference, True)
    assert not rx.settle(replace(half, reset=True), True)
    assert rx.settle(replace(reference, strips=STRIPS, intra=True), True)


def test_causal_pli_and_cutover_size():
    c = example()
    s = c.scenario
    encoder = Encoder(c, Arm("B0"), 6, 0, 10, control=True)
    frame = Frame(0, 0, 9, (0,), 100, 0, True, False, False)
    encoder.settle(frame, {}, 10)
    assert encoder.pli_at == 30
    assert encoder.decide(1, 29, 29, 30, ())[-1] is False
    size, count, _, _, intra = encoder.decide(2, 30, 30, 33, ())
    assert intra and size == 6 * encoder.nominal_p and count == STRIPS
    assert encoder.pli_count == 1
    plain = break_slots(s, Arm("B0"))
    assert plain * s.radio.slot_ms == 7
    assert break_slots(s, Arm("B3")) * s.radio.slot_ms == 114
    assert break_slots(s, Arm("B3+guard", psi="guard")) == break_slots(s, Arm("B3"))
    assert Arm("B0+timer", psi="timer").family == "B0"
    links = link_map(s, (s.traffic.cutover, s.traffic.cutover + 34), plain)
    assert links[0].arrival == s.traffic.cutover + plain + s.traffic.path_b
    assert links[1].arrival == s.traffic.cutover + 34 + s.traffic.path_b


def test_codec_off_reproduces_m10_packet_results():
    c = example()
    s = replace(c.scenario, traffic=replace(c.scenario.traffic, generator="none"))
    m10 = Episode.build(s, c.seed, trace=c.episode.trace)
    spec = Spec("EDF-drop-530", "EDF-drop", drop_margin=530)
    original = m10.run(spec, incumbent=spec)
    encoder, result = simulate(c, Arm("OFF"), 4, 60, 30)
    original_frames = {}
    for packet in m10.packets:
        if packet.ue == 0:
            delivered = original.completed.get(packet.id, s.stop) <= packet.deadline
            original_frames[packet.frame] = original_frames.get(packet.frame, True) and delivered
    assert original_frames == {number: met for number, (met, _) in encoder.outcomes.items()}
    assert all(met == usable for met, usable in encoder.outcomes.values())
    assert original.grants == result.grants


def test_shared_control_fixed_cohort_and_oracle():
    c = example()
    control = simulate(c, Arm("B1-k4", period=4), 4, 60, 30, control=True)
    repeat = simulate(c, Arm("B1-k4", period=4), 4, 60, 30, control=True)
    cold = simulate(c, Arm("B0"), 4, 60, 30)
    warm = simulate(c, Arm("B3"), 4, 60, 30)
    for w in (100, 200):
        a, b, x, y = [score(c, *sample, w) for sample in (control, repeat, cold, warm)]
        assert a == b
        assert a["usable"] - b["usable"] == 0
        assert a["protected_n"] == x["protected_n"] == y["protected_n"]
        assert a["rival_n"] == x["rival_n"] == y["rival_n"]
        assert a["be_offered"] == x["be_offered"] == y["be_offered"]
        assert all(r["rate_error_bytes"] == 0 for r in (a, b, x, y))
        assert max(x["usable"], y["usable"]) <= upper_bound(c, w)


def test_importance_guard_only_drops_low_set():
    s = example().scenario
    low = Packet(0, 0, 0, 400, 0, 0, 9, "new", 0)
    high = Packet(1, 1, 0, 800, 1, 1, 4, "new", 1)
    curve = (0,) * s.radio.prbs + (1000,)
    caps = (curve, curve)
    view = View(4, (1200, 0), caps, (1,), (0,), frozenset(), (1, 1), ((low, high), ()))
    spec = Spec("EDF-drop-530", "EDF-drop", drop_margin=530)
    assert not CodecPolicy(spec, s, {0: False, 1: True}, "off").drops(view)
    assert set(CodecPolicy(spec, s, {0: False, 1: True}, "guard").drops(view)) == {0}
    assert not CodecPolicy(spec, s, {0: True, 1: True}, "guard").drops(view)


def test_causal_cap_and_hindsight_use_distinct_information():
    c = example()
    t = c.scenario.traffic.cutover
    arm = Arm("M1", eta=0.8, delta_ms=3, limit=4, estimate="mean")
    old = Encoder(c, arm, 4, 60, 30)
    changed = replace(c, caps=c.caps[:t] + (((0,),) * 2,) * (len(c.caps) - t))
    new = Encoder(changed, arm, 4, 60, 30)
    assert old.cap(t, t, t + 6, ()) == new.cap(t, t, t + 6, ())
    oracle = replace(arm, name="OR", estimate="future")
    assert Encoder(c, oracle, 4, 60, 30).cap(t, t, t + 6, ()) > 0
    assert Encoder(changed, oracle, 4, 60, 30).cap(t, t, t + 6, ()) == 0


def test_grid_uses_every_level_and_windows_are_nested():
    full = list(physical_grid("full"))
    local = list(physical_grid("local"))
    assert len(full) == 972 and len(local) == len(set(local))
    assert set(physical_grid("method-local")) < set(local) < set(full)
    for field in ("regime", "load", "rivals", "fps", "ratio", "gop", "rtt"):
        assert {getattr(cell, field) for cell in local} == {getattr(cell, field) for cell in full}
    c = example()
    assert change_span(c.scenario) * c.scenario.radio.slot_ms > 7 + 12 * 1000 / 60
    arm = Arm("B2-k4", period=4)
    outcome = simulate(c, arm, 6, 60, 30)
    assert score(c, *outcome, 200)["protected_n"] > score(c, *outcome, 100)["protected_n"]

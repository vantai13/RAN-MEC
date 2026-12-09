from dataclasses import replace

from p3m.channel import Channel
from p3m.config import old_scenario
from p3m.policies import RR, Spec
from p3m.radio import Radio
from p3m.sim import Episode
from p3m.traffic import Packet, protected_deliveries


def test_cutover_mechanisms():
    source = [(2, 10, 0), (3, 10, 1), (4, 10, 2), (5, 10, 3), (6, 10, 4)]
    traffic = replace(old_scenario().traffic, cutover=4, path_a=3, path_b=1, overlap=2,
                      downtime=2, deadline=2, old_queue=2, old_rate=1)
    arrivals = {}
    for generator in ("G1", "G2", "G3", "G4"):
        rows = protected_deliveries(replace(traffic, generator=generator), source, 1)
        arrivals[generator] = [(logical, arrival) for logical, _, arrival, _, _ in rows]
    assert arrivals["G1"] == [(0, 5), (1, 6), (2, 5), (3, 6), (4, 7)]
    assert arrivals["G2"] == [(0, 5), (1, 6), (2, 7), (2, 5), (3, 8), (3, 6), (4, 7)]
    assert arrivals["G3"] == [(0, 5), (1, 6), (2, None), (3, 7), (4, 7)]
    assert arrivals["G4"] == [(0, 7), (1, 8), (2, 5), (3, 6), (4, 7)]
    paced = replace(traffic, generator="G3", deadline=8, pace=1)
    assert [row[2] for row in protected_deliveries(paced, source, 1)] == [5, 6, 7, 8, 9]


def test_harq_waits_for_downlink_and_uses_same_prbs():
    base = old_scenario()
    config = replace(base, radio=Radio("NR", 6, (14, 0, 14), control_symbols=1),
                     channel=Channel("fixed", (28,)), traffic=replace(base.traffic, competitors=0),
                     t0=0, stop=3, score_start=0, score_end=3, harq=True, bler=1, harq_delay=1)
    p = Packet(0, 0, 0, 8, 0, 0, 2, "new")
    episode = Episode.build(config, 17, (p,))
    output = episode.run(RR, log=True)
    assert output.completed == {0: 2}
    sent, retried = [row for row in output.events if row[1].startswith("harq")]
    assert sent[0] == 0 and retried[0] == 2 and sent[3] == retried[3] > 0
    assert output.grants[1][1] == (0,)


def test_drop_uses_current_capacity_and_optimistic_future():
    base = old_scenario()
    config = replace(base, radio=Radio("LTE", 1), channel=Channel("trace", (), ((0,), (28,), (28,))),
                     traffic=replace(base.traffic, competitors=0), t0=0, stop=3, score_start=0, score_end=3)
    packets = (Packet(0, 0, 0, 20, 0, 0, 0, "new"),
               Packet(1, 1, 0, 20, 0, 0, 1, "new"))
    result = Episode.build(config, 17, packets).run(Spec("drop", "EDF-drop"))
    assert result.dropped == {0: (0, "policy")} and result.completed == {1: 1}


def test_i0_and_i1_ignore_future_traffic_and_channel():
    base = old_scenario()
    config = replace(base, radio=Radio("LTE", 6), t0=0, stop=3, score_start=0, score_end=3)
    pending = (Packet(0, 0, 0, 800, 0, 0, 2, "new"),
               Packet(1, 1, 1, 500, 0, 0, 1, "competitor"))
    surprise = Packet(2, 2, 0, 530, 1, 1, 2, "new")
    a = Episode.build(config, 17, pending, trace=((28, 28), (28, 28), (28, 28)))
    b = Episode.build(config, 17, (*pending, surprise), trace=((28, 28), (0, 0), (0, 0)))
    for spec in (RR, Spec("PF", "PF"), Spec("MW", "MW"), Spec("EDF", "EDF"),
                 Spec("EDF-drop", "EDF-drop"), Spec("SMEC", "SMEC")):
        assert a.run(spec).grants[0] == b.run(spec).grants[0]


def test_pacing_uses_fixed_unpaced_scored_population():
    base = old_scenario()
    traffic = replace(base.traffic, first=11, offered_start=11, offered_stop=12, competitor_stop=12,
                      generator="G1", cutover=11, competitors=0, protected_rate=1, deadline=2)
    config = replace(base, traffic=traffic, channel=Channel("fixed", (28,)),
                     t0=11, stop=15, score_start=11, score_end=13)
    a = Episode.build(config, 17)
    b = Episode.build(replace(config, traffic=replace(traffic, pace_delay=2)), 17)
    assert a.score_ids == b.score_ids == {0}
    assert a.run(RR).completed[0] == 12
    assert b.run(RR).completed[0] == 14

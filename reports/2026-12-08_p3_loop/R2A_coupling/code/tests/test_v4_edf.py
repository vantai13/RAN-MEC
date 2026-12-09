from dataclasses import replace
from random import Random

from p3m.channel import Channel
from p3m.config import old_scenario
from p3m.metrics import score
from p3m.oracle import solve
from p3m.policies import Spec
from p3m.radio import Radio
from p3m.sim import Episode
from p3m.traffic import Packet


def v4():
    radio = Radio("LTE", 1)
    base = old_scenario()
    scenario = replace(base, radio=radio, channel=Channel("fixed", (28,)),
                       traffic=replace(base.traffic, competitors=0), t0=0, stop=14,
                       score_start=0, score_end=14)
    capacity = radio.capacities(28, 14)[1]
    edf = Spec("EDF", "EDF")
    checked, met, offered = 0, 0, 0
    rng = Random(102)
    for seed in range(30):
        packets = []
        for release in range(0, 12, 2):
            first = rng.randint(1, capacity)
            second = rng.randint(capacity + 1 - first, capacity)
            for size in (first, second):
                i = len(packets)
                packets.append(Packet(i, i, 0, size, release, release, release + 1, "new"))
        e = Episode.build(scenario, seed, packets)
        bound = solve(packets, radio, e.trace, 0, scenario.stop, exact_solo=True)
        actual = score(e, e.run(edf))["cell_met"]
        assert bound.bound == actual == len(packets)
        checked += 1
        met += actual
        offered += len(packets)
    # FIFO head has a later deadline than the second packet. Both are feasible
    # when reordered, but strict FIFO cannot meet both.
    packets = (Packet(0, 0, 0, capacity, 0, 0, 1, "new"),
               Packet(1, 1, 0, capacity, 0, 0, 0, "new"))
    e = Episode.build(scenario, 0, packets)
    inverted = [score(e, e.run(edf))["cell_met"], solve(packets, radio, e.trace, 0, 2).bound]
    assert inverted == [1, 2]
    # Even one packet can be too large when the PRB-linear upper bound exceeds
    # the exact full-band TBS. Restrict the feasible-domain identity accordingly.
    radio = Radio("LTE", 50)
    cap = radio.capacities(28, 14)[50]
    assert radio.rho(28, 14) * 50 >= cap + 1
    scenario = replace(scenario, radio=radio)
    packets = (Packet(0, 0, 0, cap + 1, 0, 0, 0, "new"),)
    e = Episode.build(scenario, 0, packets)
    relaxed = [score(e, e.run(edf))["cell_met"], solve(packets, radio, e.trace, 0, 1).bound]
    assert relaxed == [0, 1]
    assert solve(packets, radio, e.trace, 0, 1, exact_solo=True).bound == 0
    return dict(cases=checked, met=met, offered=offered, reordered_example=inverted,
                relaxed_example=relaxed, relaxed_bytes=cap + 1, exact_capacity=cap)


def test_v4_edf():
    assert v4()["cases"] == 30

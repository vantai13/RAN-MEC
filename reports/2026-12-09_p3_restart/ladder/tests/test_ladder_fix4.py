"""Regression and randomized checks for the ladder's inclusive deadline clock."""

from dataclasses import replace
from itertools import product

import numpy as np

from p3m.coupling import Evaluation
from p3m.ladder import copy_plan
from p3m.ladder_oracle import latest_ingress, slot_bounds
from p3m.mobility import downlink_capacity
from p3m.traffic import Packet
from runs.ladder import PILOT_CELLS


def configure(evaluation, releases, sizes, deadlines, mcs, *, stop, anchor, limit, commit, fail):
    ep = evaluation.ep
    ep.stop, ep.anchor, ep.limit, ep.maximum_commit, ep.fail_a = stop, anchor, limit, commit, fail
    ep.start, ep.ends, ep.rlf_watch = 0, (stop - 2, stop), stop
    ep.slow = np.full((2, stop), 10.)
    ep.releases, ep.sizes, ep.deadlines = releases, sizes, deadlines
    ep.windows = tuple(releases < end for end in ep.ends)
    ep.traffic = replace(ep.traffic, path_a=2, path_b=0)
    ep.capacity = np.asarray([downlink_capacity(ep.scenario.radio, row) for row in mcs])
    evaluation.prefix = np.pad(np.cumsum(ep.capacity, axis=1), ((0, 0), (1, 0)))
    packets = tuple(Packet(i, i, 0, int(b), int(r), int(r), int(d), "old", i)
                    for i, (r, b, d) in enumerate(zip(releases, sizes, deadlines, strict=True)))
    evaluation.slot_layout = packets, tuple(((), {}, tuple((int(m), 20) for m in site)) for site in mcs)
    ep._copies.clear()
    ep._paths.clear()
    ep._intervals.clear()
    evaluation.set_weight(1)
    return ep


def test_inclusive_deadline_counterexample():
    cell = replace(PILOT_CELLS[0], bw=10, lead=100)
    evaluation = Evaluation(cell, 88100, "slot")
    ep = configure(evaluation, np.array([480]), np.array([100]), np.array([482]),
                   np.full((2, 540), 20), stop=540, anchor=500, limit=500, commit=530, fail=540)
    ep.interruption = 0
    plan = copy_plan(ep, 500, 300, 530, "deadline counterexample")
    assert evaluation.slot_met(plan)[0].tolist() == [True]
    assert evaluation.solo_met(plan).tolist() == [True]
    assert latest_ingress(evaluation, ep.radio_interval(500)).tolist() == [482]
    _, _, earliest, bound, _ = slot_bounds(evaluation)
    assert bound[0, 530 - earliest].tolist() == [1, 1]
    assert [row.met for row in evaluation.score(plan)] == [1, 1]


def test_bound_dominates_every_replayed_schedule_in_random_small_episodes():
    rng = np.random.default_rng(78231)
    evaluation = Evaluation(replace(PILOT_CELLS[0], bw=10, lead=1, cross=.5), 88100, "slot")
    for _ in range(24):
        releases = np.sort(rng.integers(2, 26, 12))
        ep = configure(evaluation, releases, rng.integers(10, 22_000, len(releases)),
                       releases + rng.integers(0, 9, len(releases)),
                       rng.integers(-1, 24, (2, 32)), stop=32, anchor=12, limit=15,
                       commit=19, fail=int(rng.integers(10, 33)))
        ep.interruption = int(rng.integers(0, 4))
        ep.recovery = 3
        if rng.integers(2):
            ep.slow[1, int(rng.integers(16, 24)):] = -10.
        ep.cell = replace(ep.cell, t310=1)
        holds, starts, earliest, bounds, _ = slot_bounds(evaluation)
        for h, c in product(range(len(holds)), range(bounds.shape[1])):
            if bounds[h, c, 0] < 0:
                continue
            plan = copy_plan(ep, holds[h], starts[h], earliest + c, "random schedule")
            assert all(outcome.met <= cap for outcome, cap in zip(evaluation.score(plan), bounds[h, c], strict=True))

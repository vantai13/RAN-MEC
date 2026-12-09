"""Calibrations and regression tests for the R1A controller and M10 G3 path."""
from collections import defaultdict
from dataclasses import asdict, replace
from itertools import product
import json
from random import Random

import pytest

from runs.r1a_config import pilot_cells, scenario
from p3m.config import WORKSPACE
from p3m.migration import MigrationPlan, StateMigration, decide, edgewarp_calibration, plan_at, timeline
from p3m.traffic import protected_deliveries, protected_source
from runs.r1a import SeedRun, read_manifest, save_rows
from runs.e3_config import scenario_for


def test_edgewarp_table_4():
    model = edgewarp_calibration(2.3, .041, 82.4, 6.8)
    assert model.blocking_ms(2.3) == pytest.approx(82.4)
    assert model.blocking_ms(2.3 * .041) == pytest.approx(6.8)
    assert model.gb_s == pytest.approx(.2334074074)
    assert model.overhead_ms == pytest.approx(3.5678832117)


@pytest.mark.parametrize("break_ms,expected", [(159, (219, 160, 2)),
                                              (7, (219, 0, 1)),
                                              (0, (219, 0, 0))])
def test_s1_fixed_break_replay(break_ms, expected):
    rows = (WORKSPACE / "M10_v23/screen/production_manifest_6.jsonl").read_text().splitlines()
    records = [r for r in map(json.loads, rows)
               if r["job"]["generator"] == "G3" and r["job"]["clock"] == "release"
               and r["job"]["load"] == .9 and r["job"]["competitors"] == 4
               and r["job"]["parameters"].get("g3_break_ms") == (7 if break_ms == 0 else break_ms)]
    totals = [0, 0, 0]
    assert len(records) == 3
    for record in records:
        job = record["job"]
        s = scenario_for(job | {"axis": None, "magnitude": None})
        slot = s.radio.slot_ms
        t = s.traffic
        t = replace(t, downtime=round(break_ms/slot),
                    offered_stop=t.cutover + round(200/slot) + t.frame_jitter + 2)
        for seed in record["seeds"]:
            frames = defaultdict(list)
            source = protected_source(t, slot, Random(seed))
            fixed = list(protected_deliveries(t, source, slot))
            compatible = replace(t, migration=MigrationPlan(t.cutover, t.cutover, t.downtime))
            assert fixed == list(protected_deliveries(compatible, source, slot))
            for logical, release, arrival, _, _ in fixed:
                if t.cutover <= release <= t.cutover + round(200/slot):
                    frames[release, source[logical][2]].append(arrival)
            totals[0] += len(frames)
            for (release, _), arrivals in frames.items():
                if None in arrivals:
                    totals[1] += 1
                elif max(arrivals) >= release + t.deadline:
                    totals[2] += 1
    assert tuple(totals) == expected


def test_copy_rounds_include_concurrent_dirty_writes_and_capacity():
    model = StateMigration(2, .25, 100, 8, 2)
    trace = timeline(model, 0, 8, (), .5, 100)
    assert trace.residual == pytest.approx((2, 2, 2, 2, .2, .05, .05, .05, .05))
    assert trace.completed == (0, 0, 0, 0, 1, 2, 3, 4, 5)
    assert model.blocking_ms(trace.residual[4]) == pytest.approx(2.2)
    capped = timeline(replace(model, dirty_mb_s=10000), 0, 4, (), .5, 100)
    assert capped.residual[-1] == .5


def test_burst_writes_pause_and_future_releases_do_not_change_online_action():
    cell = pilot_cells()[2]
    base = scenario(cell)
    sample = SeedRun(cell, base, 18000, "upstream")
    plan = sample.plan("M3", (0, 2, 100))
    assert plan.commit <= sample.trigger + sample.horizon
    future = tuple(t for t in sample.releases if t <= plan.commit)
    modified = timeline(sample.model, sample.trigger, sample.trigger + sample.horizon,
                        future, sample.slot, cell.fps)
    retained = plan.commit - sample.trigger + 1
    assert modified.residual[:retained] == sample.copy.residual[:retained]
    assert modified.estimate[:retained] == sample.copy.estimate[:retained]
    assert plan == decide("M3", (0, 2, 100), sample.model, modified, sample.traffic, sample.slot,
                          sample.penalty, sample.minimum_air, sample.last_release)


def test_controllers_choose_known_copy_and_frame_boundaries():
    traffic = replace(scenario(pilot_cells()[2]).traffic, cutover=10, fps=250,
                      deadline=4, path_a=0, path_b=0)
    model = StateMigration(2, .25, 0, 8, .5)
    trace = timeline(model, 10, 28, (4, 10, 18, 26), .5, 250)
    expected = {
        "B0": ((), (10, 5, 0)),
        "B1": ((.5, 1), (14, 1, 0)),
        "B2": ((2,), (14, 1, 0)),
        "B3": ((0,), (18, 0, 4)),
        "M1": ((0,), (11, 5, 0)),
        "M2": ((.5, 25), (14, 1, 0)),
        "M3": ((0, .5, 25), (19, 1, 0)),
        "M4": ((0, .5, 25, 4), (19, 1, 8)),
    }
    for policy, (params, result) in expected.items():
        plan = decide(policy, params, model, trace, traffic, .5, 0, 1, 4)
        assert (plan.commit, plan.downtime, plan.overlap) == result


def test_half_open_break_mobility_and_conditional_fallback():
    base = scenario(pilot_cells()[2])
    traffic = replace(base.traffic, path_a=2, path_b=2, deadline=8, catchup_fps=None)
    source = [(t, 100, i) for i, t in enumerate((9, 10, 12, 15, 18, 20))]
    plan = MigrationPlan(10, 12, 6, 1, fallback=4, predicted_downtime=6, minimum_air=1)
    traffic = replace(traffic, migration=plan)
    got = tuple(a for _, _, a, _, _ in protected_deliveries(traffic, source, .5))
    assert got == (11, 13, 15, 20, 20, 22)
    off = replace(traffic, migration=replace(plan, fallback=0))
    assert tuple(a for _, _, a, _, _ in protected_deliveries(off, source, .5)) == (11, 13, 20, 20, 20, 22)


@pytest.mark.parametrize("engine,clock", list(product(("upstream", "slot"), ("release", "arrival"))))
def test_matched_control_pair_has_zero_loss(engine, clock):
    cell = pilot_cells()[2]
    item = SeedRun(cell, scenario(cell, clock), 18000, engine)
    control = MigrationPlan(item.trigger, item.trigger, 0)
    nominal = replace(item.traffic, generator="none", cutover=item.trigger)
    assert item.ingress(control) == tuple(
        arrival for _, _, arrival, _, _ in protected_deliveries(nominal, item.source, item.slot)
    )
    for row in item.evaluate(control, {100: 1, 200: 1}).values():
        assert row["loss"] == row["prewait_loss"] == row["trigger_loss"] == 0
        assert row["offered"] > 0
        assert row["competitor_met"] == row["competitor_control"]
        assert row["competitor_be_bytes"] == row["competitor_be_control_bytes"]


def test_oracle_grid_and_overlap_envelope():
    cell = replace(pilot_cells()[2], limit=50)
    item = SeedRun(cell, scenario(cell), 18000, "upstream")
    plans = (item.plan("M1", (0,)), item.plan("M4", (0, 2, 100, 8)),
             item.plan("B3", (0.5,)))
    weights = {100: 1, 200: 1}
    ordinary, extended = item.oracle(weights, plans)
    for plan in plans:
        for w, row in item.evaluate(plan, weights).items():
            assert row["loss"] >= (extended if plan.overlap else ordinary)[w]["loss"]


def test_slot_oracle_pruning_retains_the_same_grid_optimum():
    cell = replace(pilot_cells()[2], limit=8, rivals=1)
    item = SeedRun(cell, scenario(cell), 18000, "slot")
    weights = {100: 1, 200: 1}
    candidate = item.plan("M1", (0,))
    pruned, _ = item.oracle(weights, (candidate,))
    brute = {w: [] for w in weights}
    for i in range(item.horizon + 1):
        plan = plan_at(item.model, item.copy, item.trigger, i, item.slot, item.penalty, item.minimum_air)
        for w, row in item.evaluate(plan, weights).items():
            brute[w].append(row)
    assert pruned == {w: min(rows, key=lambda r: (r["loss"], r["prewait_loss"], r["trigger_loss"], r["wait_ms"]))
                      for w, rows in brute.items()}


def test_manifest_round_trip_preserves_checkpoint_identity(tmp_path):
    first, second = pilot_cells()[:2]
    cells = (first, replace(second, mb=float(second.mb)))
    manifest = tmp_path / "manifest.csv"
    save_rows(manifest, [dict(cell=cell.id, **asdict(cell)) for cell in cells])
    assert [cell.id for cell in read_manifest(manifest)] == [cell.id for cell in cells]

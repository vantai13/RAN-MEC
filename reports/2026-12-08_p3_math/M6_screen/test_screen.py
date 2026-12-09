"""Regression checks for the M6 design, measurement and checkpoint path."""

from dataclasses import replace
import json
from pathlib import Path

import pytest

from aggregate import read_records, summarize_cell, summarize_policy
from screen import CASES, EXACT, REGIMES, Episode, atomic_create, identity, manifest
from screen import paired_inputs, pilot_jobs, scenario, window_bounds, window_units, xr_load


def test_manifest_and_shards():
    jobs = list(manifest())
    assert len(jobs) == len({identity(job) for job in jobs}) == 264
    assert {job["regime"] for job in jobs} == set(REGIMES)
    assert {job["load"] for job in jobs} == {0.7, 0.9, 1.0, 1.1}
    assert {job["competitors"] for job in jobs} == {1, 4}
    assert all(job["clock"] == "arrival" and not job["harq"] for job in jobs)
    shards = [{identity(job) for job in jobs[i::8]} for i in range(8)]
    assert len(set.union(*shards)) == sum(map(len, shards)) == 264
    assert len(pilot_jobs(jobs)) == 4


@pytest.mark.parametrize("generator", [f"G{i}" for i in range(1, 7)])
def test_control_cutover_input_diff(generator):
    job = [j for j in manifest() if j["generator"] == generator][-1]
    base = scenario(job)
    seed = 49001 if generator == "G2" else 49000
    trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
    loaded, *_ = xr_load(base, trace, job["load"])
    cut = Episode.build(loaded, seed, trace=trace)
    control = Episode.build(replace(loaded, traffic=replace(loaded.traffic, generator="none")), seed, trace=trace)
    assert len(paired_inputs(control, cut)["resized_frames"]) == (generator == "G5")
    assert control.scenario.traffic.extra_competitor_packets_per_slot == cut.scenario.traffic.extra_competitor_packets_per_slot
    expected_changes = {
        "G1": "arrival", "G2": "copies", "G3": "expiry", "G4": "arrival", "G5": "size", "G6": "arrival"
    }

    def packet_columns(ep):
        return {
            "arrival": sorted((p.release, p.arrival) for p in ep.packets if not p.ue and p.id not in ep.omitted),
            "copies": sum(not p.ue for p in ep.packets),
            "expiry": len(ep.omitted),
            "size": sum(p.size for p in ep.packets if not p.ue),
        }

    col = expected_changes[generator]
    assert packet_columns(control)[col] != packet_columns(cut)[col]
    with pytest.raises(ValueError, match="Seed or channel"):
        paired_inputs(replace(control, seed=seed + 1), cut)
    with pytest.raises(ValueError, match="beyond generator"):
        paired_inputs(replace(control, scenario=replace(control.scenario, harq=True)), cut)


def test_inclusive_windows_and_episode_drain():
    from p3m.traffic import Packet
    base = scenario(next(manifest()))
    d = base.traffic.deadline
    center = base.traffic.cutover
    assert window_bounds(base, 200) == (center - d, center + 400)
    assert window_bounds(base, 100) == (center - d, center + 200)
    releases = (center - d - 1, center - d, center, center + 200, center + 201, center + 400, center + 401)
    packets = tuple(Packet(i, i, i % 2, 100, t, t, t + d - 1, "new" if not i % 2 else "competitor", i)
                    for i, t in enumerate(releases))
    trace = [(10, 10)] * base.stop
    episode = Episode.build(base, 0, packets=packets, trace=trace)
    assert [unit[1] for unit in window_units(episode, 100)] == [1, 2, 3]
    assert [unit[1] for unit in window_units(episode, 200)] == [1, 2, 3, 4, 5]
    assert base.traffic.offered_stop > center + 400 + base.traffic.frame_jitter
    assert base.stop > center + 400 + d + base.traffic.path_a


def synthetic_seed():
    def arm(source_expired, oracle):
        frames = [
            dict(ue=0, frame=0, release=2, met=not source_expired,
                 cause="source-expiry" if source_expired else None),
            dict(ue=0, frame=1, release=8, met=False, cause="solo-capacity"),
            dict(ue=0, frame=2, release=1, met=True, cause=None),
            dict(ue=1, frame=0, release=4, met=True, cause=None),
        ]
        return dict(policies={"p": dict(frames=frames)}, oracle={"100": {"1": oracle}})
    return dict(seed=1, arms={
        "control": arm(False, dict(bound=2, witness=1, mode="MILP")),
        "cutover": arm(True, dict(bound=1, witness=0, mode="MILP")),
    })


def test_aggregator_recomputes_loss_and_interval():
    seed = synthetic_seed()
    row = summarize_policy([seed], "p", 100, (2, 8))
    assert row["protected_window_frames"] == 2
    assert row["control_protected_met"] == 1 and row["cutover_protected_met"] == 0
    assert row["equal_competitor_pairs"] == 1
    assert row["new_miss_source_expiry"] == 1
    assert row["new_miss_channel_solo_capacity"] == 0
    assert row["cutover_miss_channel_solo_capacity"] == 1
    assert row["oracle_lost_frames_per_cutover"] == 1
    assert row["headroom_pp"] == 0
    assert row["equal_competitor_headroom_pp"] == 0
    seed["arms"]["control"]["oracle"]["100"]["1"]["mode"] = "LP"
    row = summarize_policy([seed], "p", 100, (2, 8))
    assert row["oracle_status"] == "bound only"
    assert row["headroom_pp"] is None
    assert (row["headroom_pp_lower"], row["headroom_pp_upper"]) == (0, 50)
    assert row["equal_competitor_headroom_pp"] is None
    assert (row["equal_competitor_headroom_pp_lower"], row["equal_competitor_headroom_pp_upper"]) == (0, 50)


def test_pilot_summaries_against_raw_counts():
    pilot = Path(__file__).resolve().parent / "pilot"
    for record in read_records(pilot):
        for row in summarize_cell(record):
            ms = row["window_ms"]
            lower, upper = record["windows"][str(ms)]
            name = row["i1_policy"]
            misses = []
            floor_optima = []
            competitor_totals = [0, 0]
            frame_count = 0
            for seed in record["seeds"]:
                paired = []
                optima = []
                for i, case in enumerate(CASES):
                    arm = seed["arms"][case]
                    window_frames = [f for f in arm["policies"][name]["frames"] if lower <= f["release"] <= upper]
                    competitors = sum(f["met"] for f in window_frames if f["ue"])
                    competitor_totals[i] += competitors
                    protected = [f for f in window_frames if f["ue"] == 0]
                    if case == "control":
                        frame_count += len(protected)
                    paired.append(sum(f["met"] for f in protected))
                    oracle = arm["oracle"][str(ms)][str(competitors)]
                    optima.append(oracle["bound"] if oracle["mode"] in EXACT else None)
                misses.append(paired[0] - paired[1])
                if None not in optima:
                    floor_optima.append(optima[0] - optima[1])
            assert frame_count == row["protected_window_frames"]
            assert competitor_totals == [row[f"i1_{case}_competitor_met"] for case in CASES]
            assert sum(misses) / len(misses) == row["i1_lost_frames_per_cutover"]
            if len(floor_optima) == len(misses):
                assert 100 * (sum(misses) - sum(floor_optima)) / frame_count == row["i1_headroom_pp"]
            else:
                assert row["i1_headroom_pp"] is None


def test_atomic_file_keeps_an_existing_checkpoint(tmp_path):
    output = tmp_path / "cell.json"
    assert atomic_create(output, {"seed": 10})
    assert not atomic_create(output, {"seed": 11})
    assert json.loads(output.read_text()) == {"seed": 10}
    assert list(tmp_path.iterdir()) == [output]

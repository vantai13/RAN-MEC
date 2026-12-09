"""Regression checks for the weighted M8 screen and its M7 invariants."""

from dataclasses import replace
import json
import pytest

from aggregate import load_band, read_records, summarize_cell, summarize_policy
from screen import CASES, EXACT, FLOORS, LEVELS, REGIMES, WEIGHTS, WINDOWS, Episode, atomic_create, cell_task, fingerprint, g4_frame_tags, identity, manifest, policy_panel
from screen import evaluate_arm, oracle_targets, paired_inputs, pilot_jobs, scenario, select_train_panel, window_bounds, window_units, xr_load
from p3m.policies import Spec
from runs.panel import scheduler_panel


def test_manifest_and_shards():
    jobs = list(manifest())
    assert len(jobs) == len({identity(job) for job in jobs}) == 592
    assert {job["regime"] for job in jobs} == set(REGIMES)
    assert {job["load"] for job in jobs} == {0.7, 0.9, 1.0, 1.1}
    assert {job["competitors"] for job in jobs} == {1, 4}
    assert not any(job["harq"] for job in jobs)
    arrival = [job for job in jobs if job["clock"] == "arrival"]
    release = [job for job in jobs if job["clock"] == "release"]
    assert len(arrival) == len(release) == 296
    assert {identity({**j, "clock": "release"}) for j in arrival} == {
        identity(j) for j in release}
    for clock in ("arrival", "release"):
        assert {(j["regime"], j["load"], j["competitors"]) for j in jobs
                if j["clock"] == clock and j["variant"] == "long-hold-240"} == {
                    (REGIMES[1], load, n) for load in (0.7, 0.9, 1.0, 1.1) for n in (1, 4)}
        for regime in REGIMES:
            stress = [j for j in jobs if j["regime"] == regime and j["variant"] == "long-hold" and j["clock"] == clock]
            assert {(j["load"], j["competitors"]) for j in stress} == {
                (load, n) for load in (0.7, 0.9, 1.0, 1.1) for n in (1, 4)}
            assert all(tuple(j["parameters"][k] for k in ("g4_hold_ms", "g4_q_a_cap_frames", "g4_mu_a_fps"))
                       == (66.5, 4, 120) for j in stress)
    shards = [jobs[i::8] for i in range(8)]
    assert len({identity(job) for shard in shards for job in shard}) == sum(map(len, shards)) == 592
    for shard in shards:
        assert len(shard) == 74
        assert {job["load"] for job in shard} == {0.7, 0.9, 1.0, 1.1}
        assert {job["regime"] for job in shard} == set(REGIMES)
        assert {job["clock"] for job in shard} == {"arrival", "release"}
    pilot = pilot_jobs(jobs)
    assert [(j["regime"], j["generator"], j["variant"], j["load"], j["competitors"], j["clock"]) for j in pilot] == [
        (REGIMES[1], "G1", "max-gap", 0.7, 4, "arrival"), (REGIMES[1], "G1", "nominal", 0.7, 1, "arrival"),
        (REGIMES[1], "G4", "long-hold", 1.1, 4, "arrival"), (REGIMES[1], "G6", "g6_hold_ms=5", 1.1, 4, "arrival")]


@pytest.mark.parametrize("generator", ["G2", "G4"])
def test_screen_weights_cover_every_arm_with_fixed_knobs(generator):
    base = scenario(next(j for j in manifest() if j["generator"] == generator))
    legacy = dict((spec.name, spec) for _, spec in scheduler_panel(base, nr=True))
    panel = policy_panel(base)
    edge = {"pace-2x", "pace-always", "delay-path-difference", "stale"}
    if generator == "G2":
        edge.add("dedup")
    assert {action for group, _, action in panel.values() if group == "E"} == edge
    for level, expected in zip(LEVELS, (10, 5, 10, 5, 10 * len(edge)), strict=True):
        assert sum(group == level for group, _, _ in panel.values()) == expected
    for level, spec, action in panel.values():
        assert spec.weight in WEIGHTS
        family, _ = spec.name.rsplit("@", 1)
        assert replace(spec, name=family + "@1", weight=1) == legacy[family + "@1"]
        if level == "E":
            assert {panel[f"E/{action}/{family}@{w:g}"][1].weight for w in WEIGHTS} == set(WEIGHTS)


@pytest.mark.parametrize("regime,protected,rival", tuple(zip(REGIMES, (15, 10, 15), (15, 15, 10), strict=True)))
def test_release_clock_uses_m2_profile_budget(regime, protected, rival):
    job = next(j for j in manifest() if j["regime"] == regime and j["generator"] == "G4" and j["clock"] == "release")
    base = scenario(job)
    ep = Episode.build(base, 49000)
    assert base.traffic.deadline * base.radio.slot_ms == protected
    assert base.traffic.rival_deadline * base.radio.slot_ms == rival
    assert all((p.deadline + 1 - p.release) * base.radio.slot_ms == (rival if p.ue else protected)
               for p in ep.packets if p.deadline is not None)


@pytest.mark.parametrize("generator", [f"G{i}" for i in range(1, 7)])
@pytest.mark.parametrize("clock", ["arrival", "release"])
def test_control_cutover_input_diff(generator, clock):
    job = [j for j in manifest() if j["generator"] == generator and j["clock"] == clock][-1]
    base = scenario(job)
    seed = 49001 if generator == "G2" else 49000
    trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
    loaded, *_ = xr_load(base, trace, job["load"])
    cut = Episode.build(loaded, seed, trace=trace)
    control = cut.matching_control()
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


def test_pilot_summaries_against_raw_counts(tmp_path):
    job = next(manifest())
    filename, _, status = cell_task(job, (49000,), True, tmp_path, fingerprint())
    assert status == "complete"
    assert cell_task(job, (49000,), True, tmp_path, fingerprint())[2] == "resume"
    for record in read_records(tmp_path):
        for row in summarize_cell(record, group_by_load=False):
            ms = str(row["window_ms"])
            lower, upper = record["windows"][ms]
            name = row["policy"]
            if name is None:
                assert row["level"] != row["best_level"]
                continue
            seed, = record["seeds"]
            met = {}
            floors = seed["competitor_floors"][ms]
            for case in CASES:
                raw = seed["arms"][case]["policies"][name]["frames"]
                frames = [f for f in raw if lower <= f["release"] <= upper]
                protected = [f for f in frames if f["ue"] == 0]
                rivals = [f for f in frames if f["ue"]]
                met[case] = sum(f["met"] for f in protected), sum(f["met"] for f in rivals)
                assert row["protected_offered"] == len(protected)
                assert row["competitor_offered"] == len(rivals)
                assert met[case] == (row[f"{case}_protected_met"], row[f"{case}_competitor_met"])
            target = floors[row["floor"]]
            assert row["common_floor_pairs"] == all(met[case][1] >= target for case in CASES)
            if row["common_floor_pairs"]:
                ctrl, cut = (seed["arms"][case]["oracle"][ms][str(target)] for case in CASES)
                loss = met["control"][0] - met["cutover"][0]
                if ctrl["mode"] in EXACT and cut["mode"] in EXACT:
                    assert row["common_floor_headroom_frames"] == loss - ctrl["bound"] + cut["bound"]
                assert row["common_floor_rbg_pp_lower"] <= row["common_floor_rbg_pp_upper"]
    output = tmp_path / filename
    partial = json.loads(output.read_text())
    partial["seeds"][0]["arms"]["control"]["oracle"].pop("200")
    output.write_text(json.dumps(partial))
    with pytest.raises(ValueError, match="Incomplete or incompatible"):
        cell_task(job, (49000,), True, tmp_path, fingerprint())


def test_unmatched_competitor_has_no_headroom():
    seed = synthetic_seed()
    cutover = seed["arms"]["cutover"]
    cutover["policies"]["p"]["frames"][-1].update(met=False, cause="solo-capacity")
    cutover["oracle"]["100"]["0"] = cutover["oracle"]["100"].pop("1")
    row = summarize_policy([seed], "p", 100, (2, 8))
    assert row["equal_competitor_pairs"] == 0 and row["unmatched_pairs"] == 1
    assert row["headroom_pp"] is None and row["headroom_pp_lower"] is None
    assert row["common_floor_headroom_pp"] is None


def test_training_choice_uses_protected_met_at_a_fixed_floor():
    panel = {name: (level, Spec(name, method, weight=weight), "unchanged")
             for name, level, method, weight in (
                 ("shed", "I1", "shed", 2), ("edf", "I1", "EDF-drop", 1),
                 ("pf", "I0", "PF", 1), ("exp", "I0", "EXP-rule", 8),
                 ("other", "I0", "PF", 4), ("ineligible", "I0", "PF", 0.5))}

    def counts(protected, competitor):
        return dict(protected_met=protected, competitor_met=competitor, competitor_offered=13)

    control = {"shed": counts(8, 10), "edf": counts(4, 11), "pf": counts(6, 10), "exp": counts(9, 10),
               "other": counts(7, 11), "ineligible": counts(12, 9)}
    cutover = {"shed": counts(8, 10), "edf": counts(6, 10), "pf": counts(6, 10), "exp": counts(8, 10),
               "other": counts(7, 11), "ineligible": counts(12, 11)}
    training = [{"arms": {case: dict.fromkeys(map(str, WINDOWS), scores)
                         for case, scores in zip(CASES, (control, cutover), strict=True)}}]
    choices = select_train_panel(training, panel)["200"]
    first, second = (choices[key] for key in FLOORS)
    assert (first["competitor_floor_numerator"], first["competitor_floor_denominator"]) == (10, 13)
    assert (second["competitor_floor_numerator"], second["competitor_floor_denominator"]) == (11, 13)
    assert first["policies"]["I0"] == first["best_policy"] == "exp"
    assert set(first["policies"]) == set(LEVELS)
    assert second["policies"]["I0"] == second["best_policy"] == "other"
    assert second["policies"]["I1"] is None
    assert oracle_targets({"control": control, "cutover": cutover}, choices, dict(zip(FLOORS, (10, 11)))) == {10, 11}


def test_common_floor_is_used_in_both_arms():
    seed = synthetic_seed()
    seed["competitor_floors"] = {"100": {FLOORS[0]: 0}}
    for case in CASES:
        seed["arms"][case]["oracle"]["100"]["0"] = dict(bound=2, witness=1, mode="MILP")
    cutover = seed["arms"]["cutover"]
    cutover["policies"]["p"]["frames"][-1].update(met=False, cause="solo-capacity")
    row = summarize_policy([seed], "p", 100, (2, 8), FLOORS[0])
    assert row["headroom_pp"] is None and row["common_floor_pairs"] == 1
    assert row["common_floor_oracle_lost_frames"] == 0 and row["common_floor_headroom_pp"] == 50
    assert (row["common_floor_rbg_pp_lower"], row["common_floor_rbg_pp_upper"]) == (0, 100)


def test_long_hold_window_covers_every_retained_frame():
    job = next(j for j in manifest() if j["variant"] == "long-hold")
    base = scenario(job)
    traffic = base.traffic
    assert (traffic.hold_slots, traffic.old_frame_cap, traffic.old_frame_fps) == (133, 4, 120)
    cutover = Episode.build(base, 49000)
    control = cutover.matching_control()
    paired_inputs(control, cutover)
    ctrl_arrivals = {p.frame: p.arrival for p in control.packets if p.ue == 0}
    held = {p.frame for p in cutover.packets if p.ue == 0 and p.arrival != ctrl_arrivals[p.frame]}
    assert len(held) == 4
    tags = g4_frame_tags(control, cutover)
    assert [tags[str(frame)] for frame in sorted(held)] == ["held", "drained", "drained", "drained"]
    assert list(tags.values()).count("first-three-new") == 3
    assert held <= {unit[1] for unit in window_units(cutover, 100) if unit[0] == 0}


def test_atomic_file_keeps_an_existing_checkpoint(tmp_path):
    output = tmp_path / "cell.json"
    assert atomic_create(output, {"seed": 10})
    assert not atomic_create(output, {"seed": 11})
    assert json.loads(output.read_text()) == {"seed": 10}
    assert list(tmp_path.iterdir()) == [output]



def test_g4_oracle_reports_frame_witnesses_and_tags(tmp_path):
    from m8_diagnostics import oracle_tag_rows
    from own_summary import summarize_level
    job = next(j for j in manifest() if j["regime"] == REGIMES[1] and j["variant"] == "long-hold"
               and j["load"] == 1.1 and j["competitors"] == 4 and j["clock"] == "release")
    filename, _, status = cell_task(job, (49000,), True, tmp_path, fingerprint())
    assert status == "complete"
    assert cell_task(job, (49000,), True, tmp_path, fingerprint())[2] == "resume"
    record, = read_records(tmp_path)
    raw = record["seeds"][0]
    for case in CASES:
        assert any(point["protected_met_frames"] is not None
                   for points in raw["arms"][case]["oracle"].values() for point in points.values())
        for points in raw["arms"][case]["oracle"].values():
            for point in points.values():
                if point["mode"] in EXACT:
                    assert len(point["protected_met_frames"]) == point["bound"]
    rows = list(oracle_tag_rows(record))
    assert {row["tag"] for row in rows if row["oracle_met"] is not None} == {
        "held", "drained", "first-three-new", "other"}
    assert all(0 <= row["witness_met"] <= row["offered"] for row in rows)
    assert all(row["oracle_met"] is None or 0 <= row["oracle_met"] <= row["offered"] for row in rows)
    own, points, tags = summarize_level(record, "200", "all")
    assert own["seed_count"] == 1 and len(points) == 4
    for point in points:
        raw_point = raw["arms"][point["case"]]["oracle"]["200"][str(point["competitor_met"])]
        assert point["oracle_upper"] == raw_point["bound"]
        selected_tags = [tag for tag in tags if (tag["role"], tag["case"]) == (point["role"], point["case"])]
        assert sum(tag["offered"] for tag in selected_tags) == point["protected_offered"]
        assert sum(tag["policy_met"] for tag in selected_tags) == point["protected_met"]
        assert sum(tag["witness_met"] for tag in selected_tags) == raw_point["witness"]
    path = tmp_path / filename
    for arm in raw["arms"].values():
        for points in arm["oracle"].values():
            for point in points.values():
                if point["protected_met_frames"]:
                    point["protected_met_frames"][0] = -1
    path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="oracle protected frame witness"):
        list(read_records(tmp_path))


def test_gate_and_stale_arrival_are_noops_but_pace_enters_cutover():
    job = next(j for j in manifest() if j["regime"] == REGIMES[1] and j["variant"] == "long-hold"
               and j["load"] == 0.9 and j["competitors"] == 1 and j["clock"] == "arrival")
    ep = Episode.build(scenario(job), 49000)
    all_specs = policy_panel(ep.scenario)
    edf = "EDF-drop-530@1"
    gate, stale, pace = (f"E/{action}/{edf}" for action in ("delay-path-difference", "stale", "pace-2x"))
    panel = {name: all_specs[name] for name in (edf, gate, stale, pace)}
    scored, _ = evaluate_arm(ep, panel, control=False, diagnostics=False)
    control, _ = evaluate_arm(ep.matching_control(), panel, control=True, diagnostics=False)
    assert scored[gate]["frames"] == scored[stale]["frames"] == scored[edf]["frames"]
    assert scored[pace]["action"] == "pace-2x"
    assert all(policy["frames"] == control[edf]["frames"] for policy in control.values())

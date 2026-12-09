from dataclasses import replace

from aggregate import floor_targets
from ownpoint import ALL_LEVELS, CASES, LEVELS, grid_targets, oracle_intervals, select_own_train
from own_summary import deadline_sanity, sanity_markdown, screening_flag, summarize_level
from p3m.traffic import protected_deliveries
from runs.e3 import edge_actions
from screen import (Episode, evaluate_arm, manifest, pilot_jobs, policy_panel, scenario,
                    test_targets as required_targets, window_bounds)


def counts(p, c, p_offered=10, c_offered=10):
    return dict(protected_met=p, competitor_met=c, protected_offered=p_offered, competitor_offered=c_offered)


def point(bound, witness, mode="MILP", *, ids=None):
    return dict(bound=bound, witness=witness, mode=mode, witness_policy="a", protected_met_frames=ids)


def test_train_grid_uses_monotonicity_without_treating_lp_as_a_lower_bound():
    scores = {str(c): counts(8 - c, c) for c in range(7)}
    assert grid_targets(scores) == {0, 1, 3, 4, 6}
    solved = {"0": point(10, 8), "1": point(9, 7, "LP"), "3": point(8, 5),
              "4": point(8, 4, "LP"), "6": point(4, 2)}
    brackets = oracle_intervals(scores, solved)
    assert brackets[0] == (10, 10)
    assert brackets[2] == (8, 9)
    assert brackets[3] == (8, 8)
    assert brackets[5] == (4, 8)


def test_train_selection_is_branch_specific_with_protected_control_and_name_ties():
    names = ("a", "b", "c", "d")
    panel = {name: ("I1", None, "") for name in names}
    panel.update({level: (level, None, "") for level in LEVELS if level != "I1"})
    control = dict(zip(names, (counts(7, 3), counts(6, 5), counts(6, 5), counts(5, 6)), strict=True))
    control.update({level: counts(2, 3) for level in panel if level not in names})
    cutover = {**control, "a": counts(4, 3), "b": counts(8, 3), "c": counts(8, 3), "d": counts(8, 3),
               "E": counts(9, 3)}
    oracle = {"control": {"3": point(7, 7), "5": point(7, 6), "6": point(7, 5)},
              "cutover": {"3": point(9, 9)}}
    training = [dict(arms={"control": {"200": control}, "cutover": {"200": cutover}},
                     oracle={case: {"200": points} for case, points in oracle.items()})]
    selection = select_own_train(training, panel)["200"]
    assert selection["I1"]["control"]["policy"] == "a"
    assert selection["I1"]["cutover"]["policy"] == "b"
    assert selection["I1"]["cutover"]["certified_minimizer"]
    assert selection["all"]["control"]["policy"] == "a"
    assert selection["all"]["cutover"]["policy"] == "E"
    assert required_targets({"control": control, "cutover": cutover}, {}, {}, selection) == {
        "control": {3, 5}, "cutover": {3}}


def test_headroom_uses_all_pairs_and_solves_at_each_role_own_counts():
    def arm(policies, oracle):
        return dict(policies={name: dict(frames=[
            dict(ue=ue, frame=i, release=0, met=i < met)
            for ue, offered, met in ((0, 5, p), (1, 5, c)) for i in range(offered)])
            for name, (p, c) in policies.items()}, oracle={"200": oracle})

    job = next(job for job in manifest() if job["generator"] == "G4")
    seeds = [dict(seed=0, arms={
        "control": arm(dict(a=(2, 4), b=(2, 1)), {"4": point(3, 2, ids=[1, 2, 3]), "1": point(4, 2)}),
        "cutover": arm(dict(a=(1, 3), b=(3, 2)), {"3": point(4, 1, ids=[0, 1, 2, 3]), "2": point(4, 3, "LP")})}),
        dict(seed=1, arms={
            "control": arm(dict(a=(1, 2), b=(4, 0)), {"2": point(2, 1), "0": point(5, 4)}),
            "cutover": arm(dict(a=(1, 0), b=(2, 2)), {"0": point(5, 2), "2": point(4, 2)})})]
    for seed in seeds:
        seed["g4_tags"] = {str(i): "held" if i < 2 else "other" for i in range(5)}
    choices = {case: dict(policy=name, mean_gap_lower=0, mean_gap_upper=0, certified_minimizer=True)
               for case, name in zip(CASES, ("a", "b"), strict=True)}
    record = dict(job=job, design={"job": job, "pilot": True}, seeds=seeds,
                  windows={"200": [0, 1]}, own_selection={"200": {"I1": choices}})
    row, points, tags = summarize_level(record, "200", "I1")
    assert row["seed_count"] == 2 and len(points) == 8
    assert row["c_ctrl_control_protected_offered"] == 10
    assert row["c_ctrl_cutover_competitor_met"] == 3
    assert row["c_cut_cutover_competitor_met"] == 4
    assert row["h_fixed_frames"] == 2.5
    assert row["h_fixed_pp"] == 50
    assert row["h_switch_pp"] is None
    assert (row["h_switch_pp_lower"], row["h_switch_pp_upper"]) == (0, 10)
    assert (row["h_switch_rbg_pp_lower"], row["h_switch_rbg_pp_upper"]) == (-20, 30)
    held = next(item for item in tags if (item["role"], item["case"], item["tag"]) == ("c_cut", "cutover", "held"))
    assert held["offered"] == held["policy_met"] == 4
    assert held["oracle_met"] is None and held["oracle_available_offered"] == 0
    covered = next(item for item in tags if (item["role"], item["case"], item["tag"]) == ("c_ctrl", "control", "held"))
    assert covered["oracle_met"] == 1 and covered["oracle_available_offered"] == 2


def test_pace_always_runs_on_both_sides_of_cutover_and_both_branches():
    job = pilot_jobs(list(manifest()))[2]
    base = scenario(job)
    ep = Episode.build(base, 49000)
    traffic = replace(base.traffic, cutover=10, old_frame_cap=0, path_a=0, path_b=0,
                      pace=1, pace_always=True)
    src = [(0, 100, 0), (0, 100, 0), (10, 100, 1), (10, 100, 1)]
    for mode in ("none", "G4"):
        deliveries = protected_deliveries(replace(traffic, generator=mode), src, base.radio.slot_ms)
        assert [row[2] for row in deliveries] == [0, 1, 10, 11]
    names = ("shed-16@1", "E/pace-2x/shed-16@1", "E/pace-always/shed-16@1")
    panel = policy_panel(base)
    for branch in (ep, ep.matching_control()):
        control = branch.scenario.traffic.generator == "none"
        paced = dict(edge_actions(branch, requested={"pace-always"}))["pace-always"]
        assert paced.frame_deadlines() == branch.frame_deadlines()
        assert paced.units.keys() == branch.units.keys()
        paired = zip(branch.packets, paced.packets, strict=True)
        assert any(p.ue == 0 and p.release < base.traffic.cutover and p.arrival < q.arrival for p, q in paired)
        scored, _ = evaluate_arm(branch, {name: panel[name] for name in names}, control=control, diagnostics=False)
        assert scored[names[2]]["action"] == "pace-always"
        assert scored[names[2]]["frames"] != scored[names[0]]["frames"]
        assert scored[names[1]]["action"] == ("unchanged" if control else "pace-2x")


def test_screening_flag_needs_all_levels_both_windows_and_positive_rbg():
    rows = [dict(window_ms=ms, level=level, h_switch_pp_lower=10, h_switch_pp_upper=15,
                 h_switch_rbg_pp_lower=0.1) for ms in (100, 200) for level in ALL_LEVELS]
    assert screening_flag({}, rows)["screening_flag"]
    rows[0]["h_switch_pp_lower"] = 9.99
    assert not screening_flag({}, rows)["screening_flag"]
    rows[0]["h_switch_pp_lower"] = 10
    rows[-1]["h_switch_rbg_pp_lower"] = 0
    assert not screening_flag({}, rows)["screening_flag"]


def test_i1_sanity_counts_expected_gain_and_lists_unexplained_gain():
    def arm(met):
        return {"policies": {"a": {"frames": [dict(ue=0, frame=f, release=1, met=f in met) for f in range(3)]}}}

    row = dict(cell_id="example", regime="uma", generator="G1", variant="max-gap", load=0.7, competitors=4,
               clock="release", window_ms=200, seed_count=1, c_ctrl="a", c_ctrl_control_protected_met=1,
               c_ctrl_cutover_protected_met=2, c_ctrl_control_protected_offered=3)
    seed = dict(arms={"control": arm({0}), "cutover": arm({1, 2})}, input_diff={"earlier_protected_frames": [1, 2]})
    record = dict(windows={"200": [0, 2]}, seeds=[seed])
    explained = deadline_sanity(record, row)
    assert explained["cutover_gain"] == 1
    assert explained["earlier_met"] == explained["new_met"] == 2
    seed["input_diff"]["earlier_protected_frames"] = [1]
    review = deadline_sanity(record, row)
    assert review["reason"] == "Claude rà soát"
    output = "\n".join(sanity_markdown([explained, review]))
    assert "| G1 | release | 200 | 2/2 | 1 | 1 |" in output
    assert "`example`" in output
    assert "| G2 | release | 200 | — | 0 | 0 |" in output


def test_all_screen_windows_release_after_warmup_and_extra_targets_leave_floor_tags_unchanged():
    for job in manifest():
        base = scenario(job)
        assert min(window_bounds(base, ms)[0] for ms in (100, 200)) >= base.t0
    seed = dict(competitor_floors={"200": {"S": 1}})
    seed["arms"] = {
        case: dict(policies={"p": {"frames": [dict(ue=1, release=0, met=met)]}},
                   oracle={"200": {"1": object()}})
        for case, met in zip(CASES, (True, False), strict=True)
    }
    assert floor_targets(seed, {"S": {"policies": {"I1": "p"}}}, "200", (0, 1)) == set()

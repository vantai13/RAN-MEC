"""Recompute M9 pilot output from raw JSON and compare shared M8 outcomes."""

import argparse
import csv
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import isclose
from pathlib import Path

CASES = ("control", "cutover")
LEVELS = ("I0", "I0+C", "I1", "I2", "E", "all")
ROLES = ("c_ctrl", "c_cut")


def csv_rows(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def close(value, expected):
    assert isclose(float(value), expected, abs_tol=1e-12), (value, expected)


def verify_shared(record, old):
    assert record["design"] == old["design"] and record["windows"] == old["windows"]
    comparisons = 0
    for new_seed, old_seed in zip(record["training"], old["training"], strict=True):
        assert new_seed["seed"] == old_seed["seed"]
        for case in CASES:
            for ms, policies in old_seed["arms"][case].items():
                for name, counts in policies.items():
                    assert new_seed["arms"][case][ms][name] == counts
                    comparisons += 1
    for new_seed, old_seed in zip(record["seeds"], old["seeds"], strict=True):
        assert new_seed["seed"] == old_seed["seed"] and new_seed["trace_sha256"] == old_seed["trace_sha256"]
        assert new_seed["g4_tags"] == old_seed["g4_tags"]
        assert new_seed["competitor_floors"] == old_seed["competitor_floors"]
        for case in CASES:
            for name, policy in old_seed["arms"][case]["policies"].items():
                assert new_seed["arms"][case]["policies"][name] == policy
                comparisons += 1
    return comparisons


def verify_choices(record, ms):
    totals = {case: {name: [0, 0, 0] for name in record["panel"]} for case in CASES}
    for record_seed in record["training"]:
        for case in CASES:
            scores = record_seed["arms"][case][ms]
            grid = record_seed["oracle"][case][ms]
            for name, score in scores.items():
                rival = score["competitor_met"]
                p = score["protected_met"]
                upper = min([entry["bound"] for target, entry in grid.items() if int(target) <= rival]
                            + [score["protected_offered"]])
                lower = max([entry["bound"] for target, entry in grid.items()
                             if int(target) >= rival and entry["mode"] != "LP"]
                            + [other["protected_met"] for other in scores.values() if other["competitor_met"] >= rival])
                metrics = totals[case][name]
                metrics[0] += lower - p
                metrics[1] += upper - p
                metrics[2] += p
    n = len(record["training"])
    for level in LEVELS:
        allowed = [name for name, spec in record["panel"].items() if level == "all" or spec["level"] == level]
        for case in CASES:
            choices = sorted((totals[case][name][1], -totals["control"][name][2], name) for name in allowed)
            hi, neg_protected, name = choices[0]
            choice = record["own_selection"][ms][level][case]
            assert choice["policy"] == name
            close(choice["mean_gap_lower"], totals[case][name][0] / n)
            close(choice["mean_gap_upper"], hi / n)
            close(choice["mean_protected_control"], -neg_protected / n)
            assert choice["certified_minimizer"] == all(
                choices[0] <= (totals[case][other][0], -totals["control"][other][2], other)
                for other in allowed if other != name)


def verify_row(record, ms, row, test_points, tag_rows):
    lo, hi = record["windows"][ms]
    test = record["seeds"]
    level = row["level"]
    selected = record["own_selection"][ms][level]
    intervals = Counter()
    tags = Counter()
    offered = None
    for role, chosen_case in zip(ROLES, CASES, strict=True):
        name = selected[chosen_case]["policy"]
        assert row[role] == name and int(row["seed_count"]) == len(test)
        for case in CASES:
            prefix = f"{role}_{case}"
            sums = Counter()
            for seed in test:
                branch = seed["arms"][case]
                frames = [f for f in branch["policies"][name]["frames"] if lo <= f["release"] <= hi]
                p = [f for f in frames if f["ue"] == 0]
                c = [f for f in frames if f["ue"] != 0]
                met = sum(f["met"] for f in p)
                rival = sum(f["met"] for f in c)
                oracle = branch["oracle"][ms][str(rival)]
                saved_point = test_points.pop((row["cell_id"], ms, level, str(seed["seed"]), role, case))
                assert saved_point["policy"] == name and saved_point["oracle_mode"] == oracle["mode"]
                for field, value in (("protected_met", met), ("protected_offered", len(p)),
                                     ("competitor_met", rival), ("competitor_offered", len(c)),
                                     ("oracle_upper", oracle["bound"]), ("oracle_witness", oracle["witness"])):
                    assert int(saved_point[field]) == value
                    sums[field] += value
                intervals[role, case, "best"] += oracle["bound"] if oracle["mode"] != "LP" else oracle["witness"]
                intervals[role, case, "feasible"] += oracle["witness"]
                if seed["g4_tags"]:
                    ids = oracle["protected_met_frames"]
                    witness = {item["frame"] for item in branch["policies"][oracle["witness_policy"]]["frames"]
                               if item["ue"] == 0 and item["met"]}
                    for f in p:
                        tag = seed["g4_tags"][str(f["frame"])]
                        for key, value in (("policy_met", f["met"]), ("offered", 1),
                                           ("witness_met", f["frame"] in witness),
                                           ("oracle_available_offered", ids is not None),
                                           ("oracle_met", ids is not None and f["frame"] in ids)):
                            tags[role, case, tag, key] += value
            if offered is None:
                offered = sums["protected_offered"]
            assert offered == sums["protected_offered"]
            for field in ("protected_met", "protected_offered", "competitor_met", "competitor_offered"):
                assert int(row[f"{prefix}_{field}"]) == sums[field]
            intervals[role, case, "upper"] = sums["oracle_upper"] - sums["protected_met"]
            for key in ("best", "feasible"):
                intervals[role, case, key] -= sums["protected_met"]
            for suffix, value in (("gap_frames_lower", intervals[role, case, "best"]),
                                  ("gap_frames_upper", intervals[role, case, "upper"]),
                                  ("rbg_frames_lower", intervals[role, case, "feasible"])):
                close(row[f"{prefix}_{suffix}"], value / len(test))
    for role, contrast in zip(ROLES, ("fixed", "switch"), strict=True):
        for low, label in (("best", ""), ("feasible", "_rbg")):
            lower = intervals[role, "cutover", low] - intervals["c_ctrl", "control", "upper"]
            upper = intervals[role, "cutover", "upper"] - intervals["c_ctrl", "control", low]
            close(row[f"h_{contrast}{label}_pp_lower"], 100 * lower / offered)
            close(row[f"h_{contrast}{label}_pp_upper"], 100 * upper / offered)
            close(row[f"h_{contrast}{label}_frames_lower"], lower / len(test))
            close(row[f"h_{contrast}{label}_frames_upper"], upper / len(test))
    if tags:
        for role in ROLES:
            for case in CASES:
                for tag in ("held", "drained", "first-three-new", "other"):
                    tag_row = tag_rows.pop((row["cell_id"], ms, level, role, case, tag))
                    for key in ("policy_met", "offered", "witness_met", "oracle_available_offered", "oracle_met"):
                        value = tags[role, case, tag, key]
                        if key == "oracle_met" and not tags[role, case, tag, "oracle_available_offered"]:
                            assert tag_row[key] == ""
                        else:
                            assert int(tag_row[key]) == value


def comparison_row(m8, floor, own):
    keys = ("cell_id", "generator", "regime", "load", "competitors", "clock", "window_ms", "floor", "level")
    floor_fields = ("policy", "common_floor_pairs", "common_floor_headroom_pp", "common_floor_rbg_pp_lower",
                    "common_floor_rbg_pp_upper", "control_protected_met", "cutover_protected_met",
                    "control_competitor_met", "cutover_competitor_met")
    own_fields = ("c_ctrl", "c_cut", "seed_count", "h_fixed_pp_lower", "h_fixed_pp_upper", "h_switch_pp_lower",
                  "h_switch_pp_upper", "h_switch_rbg_pp_lower", "h_switch_rbg_pp_upper")
    return dict(**{key: m8[key] for key in keys}, **{f"m8_{key}": m8.get(key, "") for key in floor_fields},
                **{f"m9_floor_{key}": floor.get(key, "") for key in floor_fields},
                **{f"m9_own_{key}": own[key] for key in own_fields})


def write_csv(path, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def replay_cell(path):
    from screen import one_cell

    raw = json.loads(path.read_text())
    seed = raw["seeds"][0]["seed"]
    replay = one_cell(raw["job"], (seed,), pilot=True)
    for case in CASES:
        assert replay["training"][0]["arms"][case] == raw["training"][0]["arms"][case]
        assert replay["seeds"][0]["arms"][case]["policies"] == raw["seeds"][0]["arms"][case]["policies"]
    assert replay["seeds"][0]["g4_tags"] == raw["seeds"][0]["g4_tags"]
    return 4 * len(raw["panel"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m9", required=True, type=Path)
    parser.add_argument("--m8", required=True, type=Path)
    parser.add_argument("--replay", action="store_true", help="Recheck first train and test seed with current code")
    args = parser.parse_args()
    paths = sorted((args.m9 / "raw").glob("*.json"))
    own = csv_rows(args.m9 / "own_summary.csv")
    point_csv = csv_rows(args.m9 / "own_points.csv")
    tag_csv = csv_rows(args.m9 / "own_g4_tags.csv")
    flags = csv_rows(args.m9 / "own_flags.csv")
    m8_rows = [row for row in csv_rows(args.m8 / "screen_summary.csv") if row["realized_load_band"] == "all"]
    points = {(r["cell_id"], r["window_ms"], r["level"], r["seed"], r["role"], r["case"]): r for r in point_csv}
    tags = {(r["cell_id"], r["window_ms"], r["level"], r["role"], r["case"], r["tag"]): r for r in tag_csv}
    assert len(points) == len(point_csv) and len(tags) == len(tag_csv)
    assert len(paths) == len(flags) == 6 and len(own) == 72
    same = 0
    for path in paths:
        cell_id = path.stem.rsplit("_", 1)[-1]
        record = json.loads(path.read_text())
        same += verify_shared(record, json.loads((args.m8 / "raw" / path.name).read_text()))
        cell_rows = [row for row in own if row["cell_id"] == cell_id]
        for ms in record["windows"]:
            verify_choices(record, ms)
            ms_rows = [row for row in cell_rows if row["window_ms"] == ms]
            assert {r["level"] for r in ms_rows} == set(LEVELS) and len(ms_rows) == len(LEVELS)
            for row in ms_rows:
                verify_row(record, ms, row, points, tags)
        flagged = all(float(r["h_switch_pp_lower"]) >= 10 and float(r["h_switch_rbg_pp_lower"]) > 0
                      for r in cell_rows)
        flag = next(flag for flag in flags if flag["cell_id"] == cell_id)
        assert flag["screening_flag"] == str(flagged)
    assert not points and not tags
    key = lambda r: (r["cell_id"], r["window_ms"], r["level"])
    floors = {(*key(row), row["floor"]): row for row in csv_rows(args.m9 / "screen_summary.csv")
              if row["realized_load_band"] == "all"}
    selected = {key(row): row for row in own}
    compare = [comparison_row(old, floors[(*key(old), old["floor"])], selected[key(old)]) for old in m8_rows]
    write_csv(args.m9 / "compare_m8.csv", compare)
    print(f"PASS: {same} shared M8 policy records, {len(own)} own summaries, {len(point_csv)} exact-C lookups, "
          f"{len(tag_csv)} tag rows, {len(flags)} flags, {len(compare)} M8 floor comparisons")
    if args.replay:
        with ProcessPoolExecutor(max_workers=6) as pool:
            same_replay = sum(pool.map(replay_cell, paths))
        print(f"PASS: {same_replay} current-code replay policy records over {len(paths)} cells")


if __name__ == "__main__":
    main()

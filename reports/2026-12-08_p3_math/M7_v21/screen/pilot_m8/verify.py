"""Independently rescore the M8 pilot from raw JSON and compare the CSV."""

from collections import Counter
import csv
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "screen_summary.csv").open(newline="") as handle:
    summary = {(r["cell_id"], r["window_ms"], r["floor"], r["level"]): r for r in csv.DictReader(handle)
               if r["realized_load_band"] == "all"}
with (root / "screen_frontier.csv").open(newline="") as handle:
    weighted = {(r["cell_id"], r["window_ms"], r["policy"]): r for r in csv.DictReader(handle)}
branches = ("control", "cutover")
levels = ("I0", "I0+C", "I1", "I2", "E")
checks = Counter()
old = [json.loads(path.read_text()) for path in sorted((root.parent / "pilot").glob("*.json"))]
with (root / "screen_g4_oracle_points.csv").open(newline="") as handle:
    tag_points = {(r["cell_id"], int(r["seed"]), r["window_ms"], r["case"], r["target"], r["tag"]): r
                  for r in csv.DictReader(handle)}


def metric(row, key, value):
    if value is None:
        assert not row[key], (key, row[key], value)
    elif isinstance(value, str):
        assert row[key] == value, (key, row[key], value)
    else:
        assert math.isclose(float(row[key]), value, rel_tol=1e-10, abs_tol=1e-10), (key, row[key], value)
    checks["summary_values"] += 1


for path in sorted((root / "raw").glob("*.json")):
    record = json.loads(path.read_text())
    cell = path.stem.rsplit("_", 1)[1]
    train, test = record["training"], record["seeds"]
    assert {s["seed"] for s in train} == set(range(48000, 48010))
    assert {s["seed"] for s in test} == set(range(49000, 49010))
    checks["cells"] += 1
    for historical in old:
        if record["job"] != historical["job"]:
            continue
        checks["matched_m7_cells"] += 1
        for earlier, later in zip(historical["seeds"], test, strict=True):
            assert earlier["seed"] == later["seed"] and earlier["trace_sha256"] == later["trace_sha256"]
            for case in branches:
                for name, matches in earlier["arms"][case]["policies"].items():
                    actual = later["arms"][case]["policies"][name]
                    assert actual["frames"] == matches["frames"], (cell, later["seed"], case, name)
                    checks["matched_m7_policy_seed_arms"] += 1
    for ms, (lower, upper) in record["windows"].items():
        if record["job"]["generator"] == "G4":
            for seed in test:
                tags = seed["g4_tags"]
                for case in branches:
                    arm = seed["arms"][case]
                    for target, point in arm["oracle"][ms].items():
                        plan = arm["policies"][point["witness_policy"]]["frames"]
                        offered, witness, oracle = Counter(), Counter(), Counter()
                        met_ids = point["protected_met_frames"]
                        for frame in plan:
                            if frame["ue"] or not lower <= frame["release"] <= upper:
                                continue
                            tag = tags[str(frame["frame"])]
                            offered[tag] += 1
                            witness[tag] += frame["met"]
                            oracle[tag] += met_ids is not None and frame["frame"] in met_ids
                        for tag, denominator in offered.items():
                            tag_row = tag_points[cell, seed["seed"], ms, case, target, tag]
                            assert int(tag_row["offered"]) == denominator and int(tag_row["witness_met"]) == witness[tag]
                            if met_ids is None:
                                assert not tag_row["oracle_met"]
                            else:
                                assert int(tag_row["oracle_met"]) == oracle[tag]
                            checks["tag_point_rows"] += 1
        train_totals = {}
        test_counts = {}
        for name, spec in record["panel"].items():
            fields = ("protected_met", "protected_offered", "competitor_met", "competitor_offered")
            train_totals[name] = tuple(tuple(sum(s["arms"][case][ms][name][key] for s in train) for key in fields)
                                       for case in branches)
            individual = []
            for seed in test:
                pair = []
                for case in branches:
                    frames = seed["arms"][case]["policies"][name]["frames"]
                    protected = [f["met"] for f in frames if f["ue"] == 0 and lower <= f["release"] <= upper]
                    competitor = [f["met"] for f in frames if f["ue"] != 0 and lower <= f["release"] <= upper]
                    pair.append((sum(protected), len(protected), sum(competitor), len(competitor)))
                individual.append(pair)
            test_counts[name] = individual
            row = weighted[cell, ms, name]
            for i, case in enumerate(branches):
                for j, key in enumerate(fields):
                    assert int(row[f"train_{case}_{key}"]) == train_totals[name][i][j]
                    assert int(row[f"test_{case}_{key}"]) == sum(pair[i][j] for pair in individual)
                    checks["frontier_values"] += 2
        shed = next(name for name in train_totals if name.startswith("shed-") and name.endswith("@2"))
        denom = train_totals[shed][0][3]
        floors = {"shed_w2_min": min(c[2] for c in train_totals[shed]),
                  "edf_w1_control": train_totals["EDF-drop-530@1"][0][2]}
        for floor, numerator in floors.items():
            eligible = sorted((name for name, (c, k) in train_totals.items() if c[2] >= numerator and k[2] >= numerator),
                              key=lambda name: (train_totals[name][1][0], train_totals[name][0][0], train_totals[name][1][2], name))
            best = eligible[-1] if eligible else None
            for level in levels:
                row = summary[cell, ms, floor, level]
                name = next((name for name in reversed(eligible) if record["panel"][name]["level"] == level), None)
                metric(row, "policy", name)
                metric(row, "best_policy", best)
                metric(row, "best_level", record["panel"][best]["level"] if best else None)
                metric(row, "train_floor_numerator", numerator)
                metric(row, "train_floor_denominator", denom)
                if name is None:
                    continue
                counts = test_counts[name]
                metric(row, "weight", record["panel"][name]["spec"]["weight"])
                metric(row, "protected_offered", sum(c[1] for c, _ in counts))
                metric(row, "competitor_offered", sum(c[3] for c, _ in counts))
                for i, case in enumerate(branches):
                    metric(row, f"{case}_protected_met", sum(pair[i][0] for pair in counts))
                    metric(row, f"{case}_competitor_met", sum(pair[i][2] for pair in counts))
                missed = len(counts)
                matched = 0
                for equal in (False, True):
                    pp_denominator = 0
                    model_lo = model_hi = rbg_lo = rbg_hi = 0
                    exact = True
                    for seed, (c, k) in zip(test, counts, strict=True):
                        assert c[1] == k[1] and c[3] == k[3]
                        common_target = math.ceil(numerator * c[3] / denom)
                        assert seed["competitor_floors"][ms][floor] == common_target
                        if equal:
                            if c[2] != k[2]:
                                continue
                            matched += 1
                            target = c[2]
                        else:
                            if min(c[2], k[2]) < common_target:
                                continue
                            missed -= 1
                            target = common_target
                        ctrl, cut = (seed["arms"][case]["oracle"][ms][str(target)] for case in branches)
                        loss = c[0] - k[0]
                        pp_denominator += c[1]
                        rbg_lo += loss + cut["witness"] - ctrl["bound"]
                        rbg_hi += loss + cut["bound"] - ctrl["witness"]
                        model_lo += loss + (cut["witness"] if cut["mode"] == "LP" else cut["bound"]) - ctrl["bound"]
                        model_hi += loss + cut["bound"] - (ctrl["witness"] if ctrl["mode"] == "LP" else ctrl["bound"])
                        exact &= ctrl["mode"] != "LP" and cut["mode"] != "LP"
                    prefix = "equal_competitor" if equal else "common_floor"
                    for key, value in (("headroom_pp", model_lo if exact else None),
                                       ("headroom_pp_lower", model_lo), ("headroom_pp_upper", model_hi),
                                       ("rbg_pp_lower", rbg_lo), ("rbg_pp_upper", rbg_hi)):
                        if equal and key.startswith("rbg"):
                            continue
                        metric(row, f"{prefix}_{key}", 100 * value / pp_denominator if pp_denominator and value is not None else None)
                metric(row, "common_floor_unmatched_pairs", missed)
                metric(row, "equal_competitor_pairs", matched)
assert checks["cells"] == 6 and checks["matched_m7_cells"] == 4
assert checks["tag_point_rows"] == len(tag_points)
assert len(summary) == len(levels) * 2 * 2 * checks["cells"]
print(dict(checks))

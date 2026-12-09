"""Rescore M10 from its manifest and raw JSON, with no simulator dependencies."""

import argparse
from collections import Counter, defaultdict
import csv
from contextlib import ExitStack
from hashlib import sha256
from itertools import accumulate
import json
from pathlib import Path
from statistics import median


HERE = Path(__file__).resolve().parent
PRODUCTION = HERE.parent / "M10_v23/screen/production_m10/s6"
CASES = ("control", "cutover")
LEVELS = ("I0", "I0+C", "I1", "I2", "E")
WINDOWS = ("200", "100")
ROLES = {"c_ctrl": "control", "c_cut": "cutover"}
EXACT = {"MILP", "witness-optimal"}
COUNT_FIELDS = ("protected_met", "protected_offered", "competitor_met", "competitor_offered")


def design_hash(design):
    return sha256(json.dumps(design, sort_keys=True).encode()).hexdigest()[:16]


def cells(raw, manifest):
    designs = {}
    with manifest.open(encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            design = json.loads(line)
            cell_id = design_hash(design)
            if cell_id in designs:
                raise ValueError(f"Duplicate manifest ID {cell_id}")
            designs[cell_id] = design

    paths = {}
    for path in sorted(raw.rglob("*.json")):
        cell_id = path.stem.rsplit("_", 1)[-1]
        if cell_id in paths:
            raise ValueError(f"Duplicate raw ID {cell_id}")
        paths[cell_id] = path
    if not designs or designs.keys() != paths.keys():
        raise ValueError(f"Manifest mismatch: missing {designs.keys() - paths.keys()}, "
                         f"unexpected {paths.keys() - designs.keys()}")

    signature = None
    for cell_id, path in paths.items():
        record = json.loads(path.read_bytes())
        design = designs[cell_id]
        train = [item["seed"] for item in record["training"]]
        test = [item["seed"] for item in record["seeds"]]
        if (record["design"] != design or record["job"] != design["job"] or test != design["seeds"]
                or not train or not test or len(set(train + test)) != len(train + test)
                or set(record["windows"]) != set(WINDOWS)):
            raise ValueError(f"Design, seed or window mismatch in {path}")
        metadata = (record["schema_version"], record["fingerprint"], record["environment"], train, test)
        if signature is None:
            signature = metadata
        if signature != metadata:
            raise ValueError(f"Mixed schema, fingerprint, environment or seed cohorts in {path}")
        job = design["job"]
        context = dict(cell_id=cell_id, regime=job["regime"], generator=job["generator"],
                       variant=job["variant"], load=job["load"], competitors=job["competitors"],
                       clock=job["clock"], harq=job["harq"],
                       generator_parameters=json.dumps(job["parameters"], sort_keys=True), pilot=design["pilot"])
        yield context, record


def bracket_by_competitor(scores, grid):
    """Build suffix feasible maxima and prefix upper minima on the C axis."""
    witness_at = {}
    offered = set()
    for score in scores.values():
        p, offered_p, c, offered_c = (score[field] for field in COUNT_FIELDS)
        if not (0 <= p <= offered_p and 0 <= c <= offered_c):
            raise ValueError(f"Invalid train counts: {score}")
        offered.add((offered_p, offered_c))
        witness_at[c] = max(p, witness_at.get(c, 0))
    if len(offered) != 1:
        raise ValueError("Inconsistent train cohort")
    offered_p, _ = offered.pop()
    ordered = sorted(witness_at)
    grid_size = min(5, len(ordered))
    required = {ordered[0]} if grid_size == 1 else {
        ordered[i * (len(ordered) - 1) // (grid_size - 1)] for i in range(grid_size)}
    points = {int(target): point for target, point in grid.items()}
    if points.keys() != required:
        raise ValueError(f"Invalid train grid: got {list(points)}, expected {sorted(required)}")

    feasible, upper = [], []
    for c in ordered:
        lower, cap = witness_at[c], offered_p
        if c in points:
            point = points[c]
            mode = point["mode"]
            cap = point["bound"]
            if mode not in EXACT | {"LP"} or not 0 <= point["witness"] <= cap <= offered_p:
                raise ValueError(f"Invalid train oracle point: {point}")
            lower = max(lower, cap if mode in EXACT else point["witness"])
        feasible.append(lower)
        upper.append(cap)

    brackets = dict(zip(ordered, zip(reversed(list(accumulate(reversed(feasible), max))),
                                     accumulate(upper, min)), strict=True))
    for c, (lo, hi) in brackets.items():
        if lo > hi:
            raise ValueError(f"Inconsistent training frontier at C={c}: [{lo}, {hi}]")
    return brackets


def train_select(training, panel, window):
    # Integer totals preserve all ties because each candidate has the same train denominator.
    totals = Counter()
    for seed in training:
        for case in CASES:
            scores = seed["arms"][case][window]
            if scores.keys() != panel.keys():
                raise ValueError(f"Missing train policy at seed {seed['seed']}, {case}, W={window}")
            brackets = bracket_by_competitor(scores, seed["oracle"][case][window])
            for name, score in scores.items():
                p = score["protected_met"]
                lo, hi = brackets[score["competitor_met"]]
                totals[case, name, "lower"] += lo - p
                totals[case, name, "upper"] += hi - p
                if case == "control":
                    totals[case, name, "met"] += p

    def choose(candidate_names, case):
        def ranking(name, endpoint):
            return totals[case, name, endpoint], -totals["control", name, "met"], name

        winner = min(candidate_names, key=lambda name: ranking(name, "upper"))
        return {
            "policy": winner,
            "mean_gap_lower": totals[case, winner, "lower"] / len(training),
            "mean_gap_upper": totals[case, winner, "upper"] / len(training),
            "mean_protected_control": totals["control", winner, "met"] / len(training),
            "certified_minimizer": all(ranking(winner, "upper") <= ranking(other, "lower")
                                       for other in candidate_names if other != winner),
        }

    choices = {}
    for level in (*LEVELS, "all"):
        names = [name for name, entry in panel.items() if level == "all" or entry["level"] == level]
        choices[level] = {role: choose(names, case) for role, case in ROLES.items()}
    return choices


def project(frames, limits):
    """Count a release-window cohort and collect met protected frame IDs."""
    cohort, protected_met = {}, set()
    p_offered, c_offered, c_met = 0, 0, 0
    start, stop = limits
    for frame in frames:
        release = frame["release"]
        if not start <= release <= stop:
            continue
        ue, frame_id = frame["ue"], frame["frame"]
        key = (ue, frame_id)
        if key in cohort:
            raise ValueError(f"Repeated frame {key}")
        cohort[key] = release
        if ue == 0:
            p_offered += 1
            if frame["met"]:
                protected_met.add(frame_id)
        else:
            c_offered += 1
            c_met += frame["met"]
    counts = dict(zip(COUNT_FIELDS, (len(protected_met), p_offered, c_met, c_offered), strict=True))
    return counts, cohort, protected_met


def gaps_at_point(counts, point):
    p, offered_p = counts["protected_met"], counts["protected_offered"]
    witness, bound, mode = point["witness"], point["bound"], point["mode"]
    if mode not in EXACT | {"LP"} or not p <= witness <= bound <= offered_p:
        raise ValueError(f"Invalid test oracle point: {point}, {counts}")
    physical = witness - p, bound - p
    relaxed = (bound - p, bound - p) if mode in EXACT else physical
    return relaxed, physical


def add_interval_columns(row, prefix, interval, n_test, p_offered):
    for unit, scale, denominator in (("frames", 1, n_test), ("pp", 100, p_offered)):
        lo, hi = [value * scale / denominator for value in interval] if denominator else (None, None)
        row[f"{prefix}_{unit}_lower"] = lo
        row[f"{prefix}_{unit}_upper"] = hi
        row[f"{prefix}_{unit}"] = lo if lo == hi else None


def sum_intervals(intervals):
    return tuple(map(sum, zip(*intervals, strict=True)))


def rescore_window(record, context, window, diagnostics, saved_selection_mismatches):
    limits = record["windows"][window]
    choices = train_select(record["training"], record["panel"], window)
    for level, roles in choices.items():
        for role, choice in roles.items():
            diagnostics["train_choices"] += 1
            diagnostics["train_certified"] += choice["certified_minimizer"]
            diagnostics["train_nonsingleton"] += choice["mean_gap_lower"] != choice["mean_gap_upper"]
            diagnostics[f"{role}_certified"] += choice["certified_minimizer"]
            saved = record["own_selection"][window][level][ROLES[role]]
            for field, value in choice.items():
                diagnostics["raw_selection_fields"] += 1
                if saved.get(field) != value:
                    saved_selection_mismatches.writerow({
                        **context, "window_ms": window, "level": level, "role": role, "field": field,
                        "computed": value, "raw": saved.get(field),
                    })
                    diagnostics["raw_selection_mismatches"] += 1

    names = {choice["policy"] for roles in choices.values() for choice in roles.values()}
    by_arm = defaultdict(list)
    for seed in record["seeds"]:
        cohort_reference = None
        used = set()
        for case, arm in seed["arms"].items():
            points = arm["oracle"][window]
            for point in points.values():
                diagnostics[f"test_stored_mode_{point['mode']}"] += 1
            for name in sorted(names):
                counts, cohort, protected_met = project(arm["policies"][name]["frames"], limits)
                if cohort_reference is None:
                    cohort_reference = cohort
                if cohort != cohort_reference:
                    raise ValueError(f"Test cohort mismatch: {context['cell_id']}, {seed['seed']}, "
                                     f"W={window}, {case}, {name}")
                target = str(counts["competitor_met"])
                if target not in points:
                    raise ValueError(f"Missing exact-C test point: {context['cell_id']}, {seed['seed']}, "
                                     f"W={window}, {case}, {name}, C={target}")
                point = points[target]
                if (case, target) not in used:
                    used.add((case, target))
                    diagnostics[f"test_used_mode_{point['mode']}"] += 1
                relaxed, physical = gaps_at_point(counts, point)
                by_arm[case, name].append((counts, relaxed, physical, protected_met))

    n_test = len(record["seeds"])
    rows = []
    for level, roles in choices.items():
        row = {**context, "window_ms": int(window), "level": level, "seed_count": n_test}
        selected = {}
        for role, choice in roles.items():
            name = choice["policy"]
            row[role] = name
            for field in ("mean_gap_lower", "mean_gap_upper", "certified_minimizer"):
                row[f"{role}_train_{field}"] = choice[field]
            for case in CASES:
                selected[role, case] = by_arm[case, name]

        p_offered = sum(p[0]["protected_offered"] for p in selected["c_ctrl", "control"])
        bounds = {}
        for (role, case), points in selected.items():
            prefix = f"{role}_{case}"
            for field in COUNT_FIELDS:
                row[f"{prefix}_{field}"] = sum(p[0][field] for p in points)
            row[f"{prefix}_exact_pairs"] = sum(p[1][0] == p[1][1] for p in points)
            for index, label in enumerate(("gap", "rbg"), start=1):
                interval = sum_intervals(p[index] for p in points)
                bounds[role, case, label] = interval
                add_interval_columns(row, f"{prefix}_{label}", interval, n_test, p_offered)

        for kind, role in (("fixed", "c_ctrl"), ("switch", "c_cut")):
            for label, suffix in (("gap", ""), ("rbg", "_rbg")):
                ctrl_lo, ctrl_hi = bounds["c_ctrl", "control", label]
                cut_lo, cut_hi = bounds[role, "cutover", label]
                add_interval_columns(row, f"h_{kind}{suffix}",
                                     (cut_lo - ctrl_hi, cut_hi - ctrl_lo), n_test, p_offered)
        rows.append(row)

    i1 = next(row for row in rows if row["level"] == "I1")
    i1_name = i1["c_ctrl"]
    ctrl_points, cut_points = (by_arm[case, i1_name] for case in CASES)
    diagnostics["i1_test_pairs"] += n_test
    diagnostics["i1_equal_competitor_pairs"] += sum(
        ctrl[0]["competitor_met"] == cut[0]["competitor_met"]
        for ctrl, cut in zip(ctrl_points, cut_points, strict=True))
    sanity = sanity_row(record, i1, ctrl_points, cut_points)
    return rows, sanity


def sanity_row(record, i1, ctrl_points, cut_points):
    ctrl = i1["c_ctrl_control_protected_met"]
    cut = i1["c_ctrl_cutover_protected_met"]
    gained, earlier = 0, 0
    reason = "—"
    if cut > ctrl:
        for seed, ctrl_point, cut_point in zip(record["seeds"], ctrl_points, cut_points, strict=True):
            cut_only = cut_point[3] - ctrl_point[3]
            gained += len(cut_only)
            earlier += len(cut_only.intersection(seed["input_diff"]["earlier_protected_frames"]))
        reason = ("Ingress sớm hơn trong cùng budget từ release" if gained == earlier
                  and i1["generator"] in {"G1", "G6"} and i1["clock"] == "release"
                  else "Claude rà soát")
    fields = ("cell_id", "regime", "generator", "variant", "load", "competitors",
              "clock", "window_ms", "seed_count", "c_ctrl")
    return {key: i1[key] for key in fields} | {
        "control_met": ctrl, "cutover_met": cut, "offered": i1["c_ctrl_control_protected_offered"],
        "cutover_gain": cut - ctrl, "new_met": gained, "earlier_met": earlier, "reason": reason,
    }


def levels_at(rows, column, value):
    return " ".join(level for level in LEVELS
                    if any(row["level"] == level and row[column] == value for row in rows))


def min_field(rows, column):
    return None if any(row[column] is None for row in rows) else min(row[column] for row in rows)


def screening(context, rows):
    flags = dict(context)
    for window in WINDOWS:
        panel = [row for row in rows if str(row["window_ms"]) == window and row["level"] in LEVELS]
        offered = {row["c_ctrl_control_protected_offered"] for row in panel}
        if len(offered) != 1:
            raise ValueError("Inconsistent protected pp denominator")
        flags[f"w{window}_offered"] = offered.pop()
        for kind in ("fixed", "switch"):
            prefix = f"w{window}_h_{kind}"
            for endpoint in ("lower", "upper"):
                column = f"h_{kind}_pp_{endpoint}"
                smallest = min_field(panel, column)
                flags[f"{prefix}_pp_{endpoint}"] = smallest
                flags[f"{prefix}_levels_{endpoint}"] = levels_at(panel, column, smallest) if smallest is not None else ""
            flags[f"{prefix}_rbg_pp_lower"] = min_field(panel, f"h_{kind}_rbg_pp_lower")

    for kind in ("fixed", "switch"):
        flags[f"{kind}_flag_10pp"] = all(
            flags[f"w{w}_h_{kind}_pp_lower"] is not None and flags[f"w{w}_h_{kind}_pp_lower"] >= 10
            and flags[f"w{w}_h_{kind}_rbg_pp_lower"] is not None and flags[f"w{w}_h_{kind}_rbg_pp_lower"] > 0
            for w in WINDOWS)
        flags[f"{kind}_ge_5pp_windows"] = " ".join(
            w for w in WINDOWS if flags[f"w{w}_h_{kind}_pp_lower"] is not None
            and flags[f"w{w}_h_{kind}_pp_lower"] >= 5)
    return flags


def distributions(flags, group_fields):
    groups = defaultdict(list)
    for row in flags:
        groups[tuple(row[field] for field in group_fields)].append(row)
    for key, group in sorted(groups.items()):
        for window in WINDOWS:
            prefix = f"w{window}_h_fixed"
            row = dict(zip(group_fields, key, strict=True), window_ms=int(window), cells=len(group))
            row["exact_minima"] = sum(
                f[f"{prefix}_pp_lower"] is not None and f[f"{prefix}_pp_lower"] == f[f"{prefix}_pp_upper"]
                for f in group)
            for endpoint in ("lower", "upper"):
                col = f"{prefix}_pp_{endpoint}"
                defined = [f for f in group if f[col] is not None]
                row[f"defined_{endpoint}"] = len(defined)
                for op, value, support in extrema(defined, col):
                    row[f"{op}_pp_{endpoint}"] = value
                    row[f"{op}_levels_{endpoint}"] = " ".join(
                        level for level in LEVELS if any(
                            level in cell[f"{prefix}_levels_{endpoint}"].split() for cell in support))
                    if op == "max":
                        row[f"max_cells_{endpoint}"] = " ".join(f["cell_id"] for f in support)
            yield row


def extrema(rows, col):
    if not rows:
        yield "max", None, []
        yield "median", None, []
        return
    values = sorted(r[col] for r in rows)
    middle = {values[(len(values) - 1) // 2], values[len(values) // 2]}
    yield "max", values[-1], [r for r in rows if r[col] == values[-1]]
    yield "median", median(values), [r for r in rows if r[col] in middle]


def csv_output(stack, path, fields):
    handle = stack.enter_context(path.open("w", encoding="utf-8", newline=""))
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    return writer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=PRODUCTION / "raw")
    parser.add_argument("--manifest", type=Path, default=PRODUCTION / "manifest.jsonl")
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    diagnostics = Counter()
    flags, writers = [], {}
    with ExitStack() as stack:
        def write(filename, row):
            if filename not in writers:
                writers[filename] = csv_output(stack, args.out / filename, list(row))
            writers[filename].writerow(row)

        for i, (context, record) in enumerate(cells(args.raw, args.manifest), start=1):
            if i == 1:
                choices = csv_output(stack, args.out / "raw_selection_mismatches.csv",
                                     [*context, "window_ms", "level", "role", "field", "computed", "raw"])
                diagnostics.update(train_seed_count=len(record["training"]), test_seed_count=len(record["seeds"]))
            rows = []
            for window in WINDOWS:
                panel, sanity = rescore_window(record, context, window, diagnostics, choices)
                rows.extend(panel)
                for row in panel:
                    write("own_summary.csv", row)
                write("deadline_sanity.csv", sanity)
            flag = screening(context, rows)
            write("screening.csv", flag)
            flags.append(flag)
            diagnostics["cells"] += 1
            diagnostics["summary_rows"] += len(rows)
            if i % 100 == 0:
                print(f"Rescored {i} cells", flush=True)

        grouping = ("generator", "clock", "regime")
        for filename, group_fields in (
            ("distribution.csv", grouping),
            ("distribution_variants.csv", (*grouping, "variant", "generator_parameters")),
        ):
            for row in distributions(flags, group_fields):
                write(filename, row)
                diagnostics[filename] += 1

    (args.out / "rescore_metrics.json").write_text(json.dumps(diagnostics, indent=2, sort_keys=True) + "\n",
                                                   encoding="utf-8")
    print(f"Rescored {diagnostics['cells']} cells and {diagnostics['summary_rows']} rows", flush=True)


if __name__ == "__main__":
    main()

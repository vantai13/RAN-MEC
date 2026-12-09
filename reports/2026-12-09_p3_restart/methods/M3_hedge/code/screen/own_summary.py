"""Summarize own-point headroom, per-seed oracle points, and screening flags."""

import argparse
from collections import Counter
from contextlib import ExitStack
import csv
from itertools import product
from pathlib import Path

from aggregate import design_columns, read_records
from ownpoint import ALL_LEVELS, CASES, difference, gap_intervals
from runs.e3_config import GENERATORS
from screen import G4_TAGS, ROOT, WINDOWS, window_counts

ROLES = ("c_ctrl", "c_cut")


def selected_points(record, ms, level):
    limits = record["windows"][ms]
    choices = record["own_selection"][ms][level]
    names = dict(zip(ROLES, (choices[case]["policy"] for case in CASES), strict=True))
    for seed in record["seeds"]:
        points = {}
        for role, name in names.items():
            for case in CASES:
                arm = seed["arms"][case]
                counts = window_counts(arm["policies"][name], limits)
                oracle = arm["oracle"][ms][str(counts["competitor_met"])]
                gap, rbg = gap_intervals(counts, oracle)
                points[role, case] = dict(policy=name, **counts, gap=gap, rbg=rbg, oracle=oracle)
        yield seed, points


def store_interval(row, key, interval, pairs, offered):
    lo, hi = interval
    for unit, numerator, denominator in (("frames", 1, pairs), ("pp", 100, offered)):
        lower, upper = (lo * numerator / denominator, hi * numerator / denominator) if denominator else (None, None)
        row[f"{key}_{unit}_lower"] = lower
        row[f"{key}_{unit}_upper"] = upper
        row[f"{key}_{unit}"] = lower if lower == upper else None


def tag_tallies(seed, case, policy, point, limits, totals):
    arm = seed["arms"][case]
    lower, upper = limits
    tags = seed["g4_tags"]
    witness = {frame["frame"] for frame in arm["policies"][point["witness_policy"]]["frames"]
               if frame["ue"] == 0 and frame["met"]}
    oracle = point["protected_met_frames"]
    met_ids = set(oracle) if oracle is not None else None
    for frame in arm["policies"][policy]["frames"]:
        if frame["ue"] != 0 or not lower <= frame["release"] <= upper:
            continue
        frame_id = frame["frame"]
        tag = tags[str(frame_id)]
        totals[tag, "offered"] += 1
        totals[tag, "policy_met"] += frame["met"]
        totals[tag, "witness_met"] += frame_id in witness
        if met_ids is not None:
            totals[tag, "oracle_available_offered"] += 1
            totals[tag, "oracle_met"] += frame_id in met_ids


def summarize_level(record, ms, level):
    context = dict(**design_columns(record), window_ms=int(ms), level=level)
    row = {**context, "seed_count": len(record["seeds"])}
    choices = record["own_selection"][ms][level]
    for role, case in zip(ROLES, CASES, strict=True):
        row[role] = choices[case]["policy"]
        for field in ("mean_gap_lower", "mean_gap_upper", "certified_minimizer"):
            row[f"{role}_train_{field}"] = choices[case][field]
    totals = Counter()
    tags = {(role, case): Counter() for role in ROLES for case in CASES}
    point_rows = []
    for seed, points in selected_points(record, ms, level):
        cohort = {(point["protected_offered"], point["competitor_offered"]) for point in points.values()}
        if len(cohort) != 1:
            raise ValueError("Own-point cohort mismatch")
        for (role, case), point in points.items():
            prefix = f"{role}_{case}"
            values = {key: point[key] for key in ("protected_met", "protected_offered",
                                                 "competitor_met", "competitor_offered")}
            oracle = point["oracle"]
            totals.update({f"{prefix}_{key}": value for key, value in values.items()})
            for key in ("gap", "rbg"):
                totals[f"{prefix}_{key}_lo"] += point[key][0]
                totals[f"{prefix}_{key}_hi"] += point[key][1]
            totals[f"{prefix}_exact_pairs"] += point["gap"][0] == point["gap"][1]
            point_rows.append(dict(**context, seed=seed["seed"], role=role, case=case, policy=point["policy"],
                                   **values, oracle_mode=oracle["mode"], oracle_upper=oracle["bound"],
                                   oracle_witness=oracle["witness"], witness_policy=oracle["witness_policy"],
                                   gap_lower=point["gap"][0], gap_upper=point["gap"][1]))
            if seed["g4_tags"]:
                tag_tallies(seed, case, point["policy"], oracle, record["windows"][ms], tags[role, case])
        for kind, role in zip(("fixed", "switch"), ROLES, strict=True):
            for bound in ("gap", "rbg"):
                lo, hi = difference(points[role, "cutover"][bound], points["c_ctrl", "control"][bound])
                totals[f"h_{kind}_{bound}_lo"] += lo
                totals[f"h_{kind}_{bound}_hi"] += hi

    pairs = row["seed_count"]
    offered = totals["c_ctrl_control_protected_offered"]
    tag_rows = []
    for (role, case), tag_counts in tags.items():
        prefix = f"{role}_{case}"
        for field in ("protected_met", "protected_offered", "competitor_met", "competitor_offered", "exact_pairs"):
            row[f"{prefix}_{field}"] = totals[f"{prefix}_{field}"]
        for bound in ("gap", "rbg"):
            key = f"{prefix}_{bound}"
            store_interval(row, key, (totals[f"{key}_lo"], totals[f"{key}_hi"]), pairs, offered)
        if tag_counts:
            for tag in G4_TAGS:
                values = {key: tag_counts[tag, key] for key in
                          ("offered", "policy_met", "witness_met", "oracle_available_offered", "oracle_met")}
                if not values["oracle_available_offered"]:
                    values["oracle_met"] = None
                tag_rows.append(dict(**context, role=role, case=case, policy=row[role], tag=tag, **values))
    for kind in ("fixed", "switch"):
        for ending, bound in (("", "gap"), ("_rbg", "rbg")):
            key = f"h_{kind}_{bound}"
            store_interval(row, f"h_{kind}{ending}", (totals[f"{key}_lo"], totals[f"{key}_hi"]), pairs, offered)
    return row, point_rows, tag_rows


def screening_flag(context, rows):
    minima = {}
    for ms in WINDOWS:
        subset = {row["level"]: row for row in rows if row["window_ms"] == ms}
        if set(subset) != set(ALL_LEVELS):
            raise ValueError("Incomplete level panel for screening flag")
        for key in ("h_switch_pp_lower", "h_switch_pp_upper", "h_switch_rbg_pp_lower"):
            values = [row[key] for row in subset.values()]
            minima[f"w{ms}_min_{key}"] = min(values) if all(value is not None for value in values) else None
    flagged = all(
        (value := minima[f"w{ms}_min_h_switch_pp_lower"]) is not None and value >= 10
        and (rbg := minima[f"w{ms}_min_h_switch_rbg_pp_lower"]) is not None and rbg > 0 for ms in WINDOWS)
    return dict(**context, **minima, screening_flag=flagged)


def display_range(lo, hi):
    if lo is None:
        return "—"
    return f"{lo:+.2f}" if lo == hi else f"[{lo:+.2f}, {hi:+.2f}]"


def deadline_sanity(record, row):
    """Compare both branches at the train-selected I1 control configuration."""
    ctrl = row["c_ctrl_control_protected_met"]
    cut = row["c_ctrl_cutover_protected_met"]
    reason = "—"
    new_met = earlier_met = 0
    if cut > ctrl:
        lower, upper = record["windows"][str(row["window_ms"])]
        for seed in record["seeds"]:
            met = {}
            for case in CASES:
                frames = seed["arms"][case]["policies"][row["c_ctrl"]]["frames"]
                met[case] = {f["frame"] for f in frames if f["ue"] == 0 and f["met"]
                             and lower <= f["release"] <= upper}
            gained = met["cutover"] - met["control"]
            new_met += len(gained)
            earlier_met += len(gained.intersection(seed["input_diff"]["earlier_protected_frames"]))
        reason = "Ingress sớm hơn trong cùng budget từ release" if earlier_met == new_met else "Claude rà soát"
    return {key: row[key] for key in ("cell_id", "regime", "generator", "variant", "load", "competitors",
                                     "clock", "window_ms", "seed_count", "c_ctrl")} | dict(
        control_met=ctrl, cutover_met=cut, offered=row["c_ctrl_control_protected_offered"],
        cutover_gain=cut - ctrl, new_met=new_met, earlier_met=earlier_met, reason=reason)


def sanity_markdown(rows):
    yield "## Kiểm tra protected frame đúng hạn theo generator và clock"
    yield ""
    yield ("Giữ `c_ctrl` mức I1 cho cả hai nhánh. Mỗi ô ghi số cell có cutover met cao hơn control "
           "trên tổng số cell đã chạy. Với G1/G6 release, quy kết quả phù hợp với ingress sớm hơn "
           "khi mọi frame chỉ met ở cutover đều có ingress sớm hơn trong trace gốc cùng seed. "
           "Ở G6, điều kiện này đã tính cả hold-and-flush.")
    yield ""
    yield "| Generator | Clock | W (ms) | Cutover > control | Phù hợp ingress sớm hơn | Claude rà soát |"
    yield "|---|---|---:|---:|---:|---:|"
    groups = Counter((r["generator"], r["clock"], r["window_ms"]) for r in rows)
    gains = Counter((r["generator"], r["clock"], r["window_ms"]) for r in rows if r["cutover_gain"] > 0)
    review = Counter((r["generator"], r["clock"], r["window_ms"]) for r in rows if r["reason"] == "Claude rà soát")
    for key in product(GENERATORS, ("arrival", "release"), WINDOWS):
        generator, clock, window = key
        rate = f"{gains[key]}/{groups[key]}" if groups[key] else "—"
        yield f"| {generator} | {clock} | {window} | {rate} | {gains[key] - review[key]} | {review[key]} |"
    yield ""
    yield "### Cell cần Claude rà soát"
    yield ""
    pending = [r for r in rows if r["reason"] == "Claude rà soát"]
    if pending:
        yield "| Cell | W (ms) | I1 c_ctrl | Control → cutover / offered | Test seed |"
        yield "|---|---:|---|---:|---:|"
        for r in pending:
            yield (f"| `{r['cell_id']}` {r['regime']} {r['generator']} {r['variant']} "
                   f"{r['load']} / {r['competitors']} {r['clock']} | {r['window_ms']} | `{r['c_ctrl']}` | "
                   f"{r['control_met']} → {r['cutover_met']} / {r['offered']} | {r['seed_count']} |")
    else:
        yield "Không có cell cần rà soát trong tập đã chạy."


def markdown(rows, flags, sanity):
    yield "**Người thực hiện** Codex (job M10, theo brief do Claude soạn). Tác giả chưa đọc."
    yield ""
    yield "# M10 · Headroom tại điểm riêng"
    yield ""
    yield ("Cờ sàng lọc cần `H_switch` thấp nhất qua các mức đạt ít nhất 10 pp và cận dưới RBG "
           "dương ở cả W=200 và W=100 ms. Khi oracle chỉ có cận, dùng đầu dưới để xác nhận ngưỡng. "
           "Stop rule của PROBLEM_v2 dùng đánh giá toàn lượt ở cùng mức competitor.")
    yield ""
    yield f"**Cờ sàng lọc** {sum(flag['screening_flag'] for flag in flags)}/{len(flags)} cell."
    yield ""
    yield from sanity_markdown(sanity)
    yield ""
    yield "| Cell | W (ms) | Mức | Cặp test | c_ctrl | c_cut | H_fixed (pp) | H_switch (pp) | H_switch RBG (pp) |"
    yield "|---|---:|---|---:|---|---|---:|---:|---:|"
    for row in rows:
        cell = f"{row['regime']} {row['generator']} {row['variant']}, {row['load']} / {row['competitors']}, {row['clock']}"
        values = [cell, row["window_ms"], row["level"], row["seed_count"], row["c_ctrl"], row["c_cut"]]
        values.extend(display_range(row[key + "_lower"], row[key + "_upper"])
                      for key in ("h_fixed_pp", "h_switch_pp", "h_switch_rbg_pp"))
        yield "| " + " | ".join(map(str, values)) + " |"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=ROOT / "pilot_m10" / "raw")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", type=Path, default=ROOT / "pilot_m10")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    summaries, flags, sanity = [], [], []
    with ExitStack() as stack:
        writers = {}

        def write(file, row):
            if file not in writers:
                handle = stack.enter_context((args.out / file).open("w", newline=""))
                writers[file] = csv.DictWriter(handle, fieldnames=list(row))
                writers[file].writeheader()
            writers[file].writerow(row)

        for record in read_records(args.raw, args.manifest):
            cell_rows = []
            for ms in record["windows"]:
                for level in ALL_LEVELS:
                    row, points, tags = summarize_level(record, ms, level)
                    cell_rows.append(row)
                    write("own_summary.csv", row)
                    if level == "I1":
                        check = deadline_sanity(record, row)
                        sanity.append(check)
                        write("deadline_sanity.csv", check)
                    for point in points:
                        write("own_points.csv", point)
                    for tag in tags:
                        write("own_g4_tags.csv", tag)
            summaries.extend(cell_rows)
            flag = screening_flag(design_columns(record), cell_rows)
            flags.append(flag)
            write("own_flags.csv", flag)
    (args.out / "own_summary.md").write_text("\n".join(markdown(summaries, flags, sanity)) + "\n")
    print(f"{len(flags)} cells, {len(summaries)} cell-window-level rows, "
          f"{sum(flag['screening_flag'] for flag in flags)}/{len(flags)} screening flags")


if __name__ == "__main__":
    main()

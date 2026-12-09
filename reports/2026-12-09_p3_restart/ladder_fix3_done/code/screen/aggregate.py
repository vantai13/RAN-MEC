"""Recompute paired M8 frontiers, floor coverage, and G4 diagnostics."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
from contextlib import ExitStack

from screen import CASES, EXACT, FLOORS, G4_TAGS, LEVELS, ROOT, WINDOWS, identity, oracle_targets, read_checkpoint, window_counts

CAUSES = {
    "source-expiry": "source_expiry",
    "ran-queue-or-scheduling": "ran_queue",
    "solo-capacity": "channel_solo_capacity",
    "path-delay": "path_delay",
}
BANDS = ("<0.7", "[0.7,0.9)", "[0.9,1.0)", "[1.0,1.1)", ">=1.1", "unavailable")


def load_band(value):
    if value is None:
        return BANDS[-1]
    return BANDS[sum(value >= edge for edge in (0.7, 0.9, 1.0, 1.1))]


def outcomes(policy, limits):
    lower, upper = limits
    result = {}
    for frame in policy["frames"]:
        if lower <= frame["release"] <= upper:
            key = frame["ue"], frame["frame"]
            if key in result:
                raise ValueError(f"Duplicate frame {key}")
            cause = CAUSES[frame["cause"]] if not frame["met"] else None
            result[key] = (frame["release"], cause)
    return result


def loss_limits(control, cutover, *, rbg=False):
    # An LP's simulation witness is feasible; its upper bound need not be.
    ctrl_lower = control["bound"] if not rbg and control["mode"] in EXACT else control["witness"]
    cut_lower = cutover["bound"] if not rbg and cutover["mode"] in EXACT else cutover["witness"]
    return ctrl_lower - cutover["bound"], control["bound"] - cut_lower


def summarize_policy(records, name, ms, limits, floor_name=None):
    counts = Counter()
    oracle_modes = Counter()
    oracle_loss_limits = []
    gap_limits = []
    rbg_gap_limits = []
    matched_frames = 0
    common_modes = Counter()
    common_gap_limits = []
    common_rbg_gap_limits = []
    common_loss_limits = []
    common_frames = 0
    p_counts = []
    c_counts = []
    for seed in records:
        met = {}
        frames = {}
        for case in CASES:
            arm = seed["arms"][case]
            frames[case] = outcomes(arm["policies"][name], limits)
            met[case] = Counter()
            for (ue, _), (_, cause) in frames[case].items():
                if cause is None:
                    met[case]["protected" if ue == 0 else "competitor"] += 1
                elif ue == 0:
                    counts[f"{case}_miss_{cause}"] += 1
            p, c = met[case]["protected"], met[case]["competitor"]
            counts[f"{case}_protected_met"] += p
            counts[f"{case}_competitor_met"] += c

        if ({k: v[0] for k, v in frames["control"].items()} !=
                {k: v[0] for k, v in frames["cutover"].items()}):
            raise ValueError(f"Frame cohort mismatch for {name}, seed {seed['seed']}")
        p_offered = sum(ue == 0 for ue, _ in frames["control"])
        c_offered = len(frames["control"]) - p_offered
        p_counts.append(p_offered)
        c_counts.append(c_offered)
        for key, (_, control_cause) in frames["control"].items():
            if key[0]:
                continue
            cutover_cause = frames["cutover"][key][1]
            if control_cause is None and cutover_cause is not None:
                counts[f"new_miss_{cutover_cause}"] += 1
            if control_cause is not None and cutover_cause is None:
                counts[f"recovered_{control_cause}"] += 1

        loss = met["control"]["protected"] - met["cutover"]["protected"]
        floor = seed.get("competitor_floors", {}).get(str(ms), {}).get(floor_name)
        if floor is not None and all(met[case]["competitor"] >= floor for case in CASES):
            points = [seed["arms"][case]["oracle"][str(ms)][str(floor)] for case in CASES]
            common_modes.update(point["mode"] for point in points)
            lo, hi = loss_limits(*points)
            common_loss_limits.append((lo, hi))
            common_gap_limits.append((loss - hi, loss - lo))
            rbg_lo, rbg_hi = loss_limits(*points, rbg=True)
            common_rbg_gap_limits.append((loss - rbg_hi, loss - rbg_lo))
            common_frames += p_offered
        if met["control"]["competitor"] != met["cutover"]["competitor"]:
            continue
        counts["equal_competitor_pairs"] += 1
        matched_frames += p_offered
        ctrl, cut = (seed["arms"][case]["oracle"][str(ms)][str(met[case]["competitor"])] for case in CASES)
        oracle_modes.update((ctrl["mode"], cut["mode"]))
        lo, hi = loss_limits(ctrl, cut)
        oracle_loss_limits.append((lo, hi))
        gap_limits.append((loss - hi, loss - lo))
        rbg_lo, rbg_hi = loss_limits(ctrl, cut, rbg=True)
        rbg_gap_limits.append((loss - rbg_hi, loss - rbg_lo))
    keys = ("control_protected_met", "cutover_protected_met", "control_competitor_met",
            "cutover_competitor_met", "equal_competitor_pairs")
    keys += tuple(f"{prefix}_{cause}" for prefix in ("control_miss", "cutover_miss", "new_miss", "recovered")
                  for cause in CAUSES.values())
    result = {key: counts[key] for key in keys}
    n = len(records)
    matched = counts["equal_competitor_pairs"]
    exact = matched and all(mode in EXACT for mode in oracle_modes)
    oracle_lo, oracle_hi = (sum(x[i] for x in oracle_loss_limits) for i in (0, 1))
    gap_lo, gap_hi = (sum(x[i] for x in gap_limits) for i in (0, 1))
    common = len(common_gap_limits)
    common_exact = common and all(mode in EXACT for mode in common_modes)
    common_lo, common_hi = (sum(x[i] for x in common_gap_limits) for i in (0, 1))
    common_oracle_lo, common_oracle_hi = (sum(x[i] for x in common_loss_limits) for i in (0, 1))
    def average(value, denominator):
        return value / denominator if denominator else None

    result.update(
        policy=name,
        protected_window_frames=sum(p_counts), competitor_window_frames=sum(c_counts),
        protected_frames_per_seed=p_counts, competitor_frames_per_seed=c_counts,
        lost_frames_per_cutover=(counts["control_protected_met"] - counts["cutover_protected_met"]) / n,
        unmatched_pairs=n - matched,
        oracle_status="exact model oracle" if exact else "bound only" if matched else "unavailable",
        oracle_milp_arms=oracle_modes["MILP"], oracle_witness_optimal_arms=oracle_modes["witness-optimal"],
        oracle_lp_arms=oracle_modes["LP"],
        oracle_lost_frames_per_cutover=average(oracle_lo, matched) if exact else None,
        oracle_lost_frames_lower=average(oracle_lo, matched), oracle_lost_frames_upper=average(oracle_hi, matched),
        headroom_frames=average(gap_lo, matched) if exact else None,
        headroom_frames_lower=average(gap_lo, matched), headroom_frames_upper=average(gap_hi, matched),
        headroom_pp=average(100 * gap_lo, matched_frames) if exact else None,
        headroom_pp_lower=average(100 * gap_lo, matched_frames),
        headroom_pp_upper=average(100 * gap_hi, matched_frames),
        equal_competitor_protected_frames=matched_frames,
        equal_competitor_headroom_frames=average(gap_lo, matched) if exact else None,
        equal_competitor_headroom_pp=average(100 * gap_lo, matched_frames) if exact else None,
        equal_competitor_headroom_pp_lower=average(100 * gap_lo, matched_frames),
        equal_competitor_headroom_pp_upper=average(100 * gap_hi, matched_frames),
        equal_competitor_rbg_pp_lower=average(100 * sum(lo for lo, _ in rbg_gap_limits), matched_frames),
        equal_competitor_rbg_pp_upper=average(100 * sum(hi for _, hi in rbg_gap_limits), matched_frames),
        common_floor_rbg_pp_lower=average(100 * sum(lo for lo, _ in common_rbg_gap_limits), common_frames),
        common_floor_rbg_pp_upper=average(100 * sum(hi for _, hi in common_rbg_gap_limits), common_frames),
        common_floor_pairs=common, common_floor_unmatched_pairs=n - common, common_floor_protected_frames=common_frames,
        common_floor_oracle_status="exact model oracle" if common_exact else "bound only" if common else "unavailable",
        common_floor_oracle_lost_frames=average(common_oracle_lo, common) if common_exact else None,
        common_floor_oracle_lost_frames_lower=average(common_oracle_lo, common),
        common_floor_oracle_lost_frames_upper=average(common_oracle_hi, common),
        common_floor_headroom_frames=average(common_lo, common) if common_exact else None,
        common_floor_headroom_frames_lower=average(common_lo, common),
        common_floor_headroom_frames_upper=average(common_hi, common),
        common_floor_headroom_pp=average(100 * common_lo, common_frames) if common_exact else None,
        common_floor_headroom_pp_lower=average(100 * common_lo, common_frames),
        common_floor_headroom_pp_upper=average(100 * common_hi, common_frames),
    )
    return result


def design_columns(record):
    job = record["job"]
    return dict(cell_id=identity(record["design"])[:16],
                **{k: v for k, v in job.items() if k != "parameters"},
                generator_parameters=json.dumps(job["parameters"], sort_keys=True),
                pilot=record["design"]["pilot"])


def summarize_cell(record, *, group_by_load=True):
    bands = {"all": record["seeds"]}
    if group_by_load:
        bands.update({band: [] for band in BANDS})
        for seed in record["seeds"]:
            bands[load_band(seed["realized_pre_cutover_load"])].append(seed)
    for band, records in bands.items():
        if records:
            yield from summarize_band(record, band, records)


def summarize_band(record, band, records):
    # Every panel member has the same offered cohort, including source expiry.
    ref = next(iter(record["panel"]))
    for ms in WINDOWS:
        limit = record["windows"][str(ms)]
        offered = [window_counts(r["arms"]["control"]["policies"][ref], limit) for r in records]
        context = dict(**design_columns(record), realized_load_band=band, window_ms=ms,
                       window_start_slot=limit[0], window_end_slot_inclusive=limit[1],
                       seed_count=len(records), seed_ids=" ".join(str(r["seed"]) for r in records),
                       protected_offered=sum(c["protected_offered"] for c in offered),
                       competitor_offered=sum(c["competitor_offered"] for c in offered),
                       target_load_attainable_pairs=sum(r["target_load_attainable"] for r in records),
                       realized_xr_over_nominal_pairs=sum(r["realized_xr_over_nominal"] for r in records),
                       realized_load_per_seed=json.dumps({r["seed"]: r["realized_pre_cutover_load"] for r in records}),
                       realized_xr_load_per_seed=json.dumps({r["seed"]: r["realized_pre_cutover_xr_load"] for r in records}),
                       cpu_seconds=record["cpu_seconds"], wall_seconds=record["wall_seconds"],
                       peak_rss_kib=record["peak_rss_kib"])
        for floor_name, choice in record["selection"][str(ms)].items():
            for level, name in choice["policies"].items():
                metrics = summarize_policy(records, name, ms, limit, floor_name) if name is not None else {}
                yield dict(**context, floor=floor_name, level=level,
                           policy=name, weight=record["panel"][name]["spec"]["weight"] if name else None,
                           edge_action=record["panel"][name]["edge_action"] if name else None,
                           best_level=choice["best_level"], best_policy=choice["best_policy"],
                           train_floor_reference=choice["reference"],
                           train_floor_numerator=choice["competitor_floor_numerator"],
                           train_floor_denominator=choice["competitor_floor_denominator"],
                           test_floor_per_seed=json.dumps({r["seed"]: r["competitor_floors"][str(ms)][floor_name] for r in records}),
                           **{key: value for key, value in metrics.items() if key != "policy"})


def frontier_rows(record):
    """Provide the full weighted grid on both splits, independent of selection."""
    for ms, limits in record["windows"].items():
        for name, policy in record["panel"].items():
            row = dict(**design_columns(record), window_ms=int(ms), level=policy["level"], policy=name,
                       weight=policy["spec"]["weight"], edge_action=policy["edge_action"])
            for split, records in (("train", record["training"]), ("test", record["seeds"])):
                for case in CASES:
                    totals = Counter()
                    for seed in records:
                        branch = seed["arms"][case]
                        totals.update(branch[ms][name] if split == "train" else window_counts(branch["policies"][name], limits))
                    row.update({f"{split}_{case}_{key}": value for key, value in totals.items()})
            yield row


def floor_targets(seed, choices, ms, limits):
    names = {name for choice in choices.values() for name in choice["policies"].values() if name}
    counts = {case: {name: window_counts(arm["policies"][name], limits) for name in names}
              for case, arm in seed["arms"].items()}
    return oracle_targets(counts, choices, seed["competitor_floors"][ms])


def tag_rows(record):
    if record["job"]["generator"] != "G4":
        return
    for ms, choices in record["selection"].items():
        lower, upper = record["windows"][ms]
        targets = {seed["seed"]: floor_targets(seed, choices, ms, (lower, upper)) for seed in record["seeds"]}
        for floor_name, choice in choices.items():
            tallies = Counter()
            for seed in record["seeds"]:
                tags = seed["g4_tags"]
                for case, arm in seed["arms"].items():
                    for level, name in choice["policies"].items():
                        if name is None:
                            continue
                        for frame in arm["policies"][name]["frames"]:
                            if frame["ue"] == 0 and lower <= frame["release"] <= upper:
                                key = case, level, name, tags[str(frame["frame"])]
                                tallies[(*key, "offered")] += 1
                                tallies[(*key, "met")] += frame["met"]
                    target = seed["competitor_floors"][ms][floor_name]
                    if target not in targets[seed["seed"]]:
                        continue
                    point = arm["oracle"][ms][str(target)]
                    witness = arm["policies"][point["witness_policy"]]["frames"]
                    met_ids = point["protected_met_frames"]
                    met = set(met_ids) if met_ids is not None else None
                    for frame in witness:
                        if frame["ue"] or not lower <= frame["release"] <= upper:
                            continue
                        tag = tags[str(frame["frame"])]
                        key = case, "RBG witness", None, tag
                        tallies[(*key, "offered")] += 1
                        tallies[(*key, "met")] += frame["met"]
                        if met is not None:
                            key = case, "oracle", None, tag
                            tallies[(*key, "offered")] += 1
                            tallies[(*key, "met")] += frame["frame"] in met
            for case, level, name, tag, measure in tallies:
                if measure == "offered":
                    key = case, level, name, tag
                    yield dict(**design_columns(record), window_ms=int(ms), floor=floor_name, case=case,
                               level=level, policy=name, tag=tag, met=tallies[(*key, "met")],
                               offered=tallies[(*key, "offered")])


def read_records(folder, expected=None):
    keys = set()
    signatures = set()
    cohorts = set()
    for path in sorted(folder.rglob("*.json")):
        record = read_checkpoint(path)
        design = record["design"]
        key = identity(design)
        if key in keys:
            raise ValueError(f"Duplicate cell {path}")
        keys.add(key)
        signatures.add((record["fingerprint"], identity(record["environment"])))
        cohorts.add((design["pilot"], tuple(design["seeds"])))
        if len(signatures) != 1 or len(cohorts) != 1:
            raise ValueError("Mixed fingerprints or mixed seed cohorts")
        yield record
    if not keys:
        raise ValueError("No raw cells")
    if expected is not None:
        manifest_keys = {identity(json.loads(line)) for line in expected.read_text().splitlines() if line.strip()}
        if manifest_keys != keys:
            raise ValueError(f"Manifest mismatch: {len(manifest_keys - keys)} missing, {len(keys - manifest_keys)} unexpected")


def summary_markdown(rows):
    yield "**Người thực hiện** Codex (job M10, theo brief do Claude soạn). Tác giả chưa đọc."
    yield ""
    yield "# M10 · Bảng phụ theo quy tắc sàn competitor của M8"
    yield ""
    yield "Mỗi dòng dùng toàn bộ test seed của cell. Cột headroom dùng các cặp đạt sàn ở cả hai nhánh."
    yield ""
    yield "| Cell | W (ms) | Sàn train | Mức | Policy và trọng số | Protected control → cutover | Competitor control → cutover | Hụt sàn | Headroom (frame/ca và pp) | Cận RBG (pp) | Cùng số competitor (cặp và pp) |"
    yield "|---|---:|---:|---|---|---|---|---:|---|---|---|"

    def interval(row, stem, digits=2):
        value, lo, hi = (row.get(stem + suffix) for suffix in ("", "_lower", "_upper"))
        if value is not None:
            return f"{value:+.{digits}f}"
        return "—" if lo is None else f"[{lo:+.{digits}f}; {hi:+.{digits}f}]"

    for row in rows:
        design = f"{row['regime']} {row['generator']} {row['variant']}, {row['load']} / {row['competitors']}, {row['clock']}"
        floor = f"{row['floor']} {row['train_floor_numerator']}/{row['train_floor_denominator']}"
        level = f"**{row['level']}**" if row["level"] == row["best_level"] else row["level"]
        values = [design, row["window_ms"], floor, level, row["policy"] or "—"]
        for traffic in ("protected", "competitor"):
            values.append("—" if row["policy"] is None else
                          f"{row[f'control_{traffic}_met']} → {row[f'cutover_{traffic}_met']} / {row[f'{traffic}_offered']}")
        if row["policy"] is None:
            values += ["—"] * 4
        else:
            values += [f"{row['common_floor_unmatched_pairs']}/{row['seed_count']}",
                       f"{interval(row, 'common_floor_headroom_frames')} · {interval(row, 'common_floor_headroom_pp')}",
                       interval(row, "common_floor_rbg_pp"),
                       f"{row['equal_competitor_pairs']}/{row['seed_count']} · {interval(row, 'equal_competitor_headroom_pp')}"]
        yield "| " + " | ".join(map(str, values)) + " |"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=ROOT / "pilot_m10" / "raw")
    parser.add_argument("--out", type=Path, default=ROOT / "pilot_m10")
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    all_rows = []
    with ExitStack() as stack:
        writers = {}
        count = 0
        for record in read_records(args.raw, args.manifest):
            count += 1
            for filename, rows in (("screen_summary.csv", summarize_cell(record)),
                                   ("screen_frontier.csv", frontier_rows(record)),
                                   ("screen_g4_tags.csv", tag_rows(record))):
                for row in rows:
                    # Unavailable rows in the selected summary omit metric values.
                    if filename == "screen_summary.csv":
                        all_rows.append(row)
                        continue
                    if filename not in writers:
                        handle = stack.enter_context((args.out / filename).open("w", newline=""))
                        writers[filename] = csv.DictWriter(handle, fieldnames=list(row))
                        writers[filename].writeheader()
                    writers[filename].writerow(row)
    fields = list(dict.fromkeys(key for row in all_rows for key in row))
    with (args.out / "screen_summary.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(all_rows)
    (args.out / "screen_summary.md").write_text("\n".join(summary_markdown(
        row for row in all_rows if row["realized_load_band"] == "all")) + "\n")
    print(f"{count} cells, {len(all_rows)} cell-window-floor-level-band rows")


if __name__ == "__main__":
    main()

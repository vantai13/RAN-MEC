"""Recompute M6 scores and paired headroom from the per-cell raw files."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
from statistics import mean

from screen import CASES, EXACT, LEVELS, ROOT, WINDOWS, identity

CAUSES = {
    "source-expiry": "source_expiry",
    "ran-queue-or-scheduling": "ran_queue",
    "solo-capacity": "channel_solo_capacity",
    "path-delay": "path_delay",
}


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


def summarize_policy(records, name, ms, limits):
    counts = Counter()
    oracle_modes = Counter()
    oracle_loss_limits = []
    gap_limits = []
    matched_limits = []
    matched_frames = 0
    matched_exact = True
    p_counts = []
    c_counts = []
    for seed in records:
        met = {}
        frames = {}
        frontiers = {}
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
            point = arm["oracle"][str(ms)][str(c)]
            frontiers[case] = point
            oracle_modes[point["mode"]] += 1
            if not p <= point["witness"] <= point["bound"] <= sum(ue == 0 for ue, _ in frames[case]):
                raise ValueError(f"Oracle/witness/scoring mismatch for {name}, seed {seed['seed']}")
            counts[f"{case}_protected_met"] += p
            counts[f"{case}_competitor_met"] += c

        if ({k: v[0] for k, v in frames["control"].items()} !=
                {k: v[0] for k, v in frames["cutover"].items()}):
            raise ValueError(f"Frame cohort mismatch for {name}, seed {seed['seed']}")
        p_offered = sum(ue == 0 for ue, _ in frames["control"])
        c_offered = len(frames["control"]) - p_offered
        p_counts.append(p_offered)
        c_counts.append(c_offered)
        if met["control"]["competitor"] == met["cutover"]["competitor"]:
            counts["equal_competitor_pairs"] += 1
        for key, (_, control_cause) in frames["control"].items():
            if key[0]:
                continue
            cutover_cause = frames["cutover"][key][1]
            if control_cause is None and cutover_cause is not None:
                counts[f"new_miss_{cutover_cause}"] += 1
            if control_cause is not None and cutover_cause is None:
                counts[f"recovered_{control_cause}"] += 1

        ctrl, cut = (frontiers[case] for case in CASES)
        # A relaxed frontier's witness is feasible but need not attain the
        # upper bound. Subtracting two upper bounds alone does not bound loss.
        ctrl_lo = ctrl["bound"] if ctrl["mode"] in EXACT else ctrl["witness"]
        cut_lo = cut["bound"] if cut["mode"] in EXACT else cut["witness"]
        lo, hi = ctrl_lo - cut["bound"], ctrl["bound"] - cut_lo
        oracle_loss_limits.append((lo, hi))
        loss = met["control"]["protected"] - met["cutover"]["protected"]
        gap_limits.append((loss - hi, loss - lo))
        if met["control"]["competitor"] == met["cutover"]["competitor"]:
            matched_limits.append(gap_limits[-1])
            matched_frames += p_offered
            matched_exact &= ctrl["mode"] in EXACT and cut["mode"] in EXACT

    keys = ("control_protected_met", "cutover_protected_met", "control_competitor_met",
            "cutover_competitor_met", "equal_competitor_pairs")
    keys += tuple(f"{prefix}_{cause}" for prefix in ("control_miss", "cutover_miss", "new_miss", "recovered")
                  for cause in CAUSES.values())
    result = {key: counts[key] for key in keys}
    exact = all(mode in EXACT for mode in oracle_modes)
    n = len(records)
    oracle_lo, oracle_hi = (sum(x[i] for x in oracle_loss_limits) for i in (0, 1))
    gap_lo, gap_hi = (sum(x[i] for x in gap_limits) for i in (0, 1))
    matched_lo, matched_hi = (sum(x[i] for x in matched_limits) for i in (0, 1))
    result.update(
        policy=name,
        protected_window_frames=sum(p_counts), competitor_window_frames=sum(c_counts),
        protected_frames_per_seed=p_counts, competitor_frames_per_seed=c_counts,
        lost_frames_per_cutover=(counts["control_protected_met"] - counts["cutover_protected_met"]) / n,
        oracle_status="exact model oracle" if exact else "bound only",
        oracle_milp_arms=oracle_modes["MILP"], oracle_witness_optimal_arms=oracle_modes["witness-optimal"],
        oracle_lp_arms=oracle_modes["LP"],
        oracle_lost_frames_per_cutover=oracle_lo / n if exact else None,
        oracle_lost_frames_lower=oracle_lo / n, oracle_lost_frames_upper=oracle_hi / n,
        headroom_frames=gap_lo / n if exact else None,
        headroom_frames_lower=gap_lo / n, headroom_frames_upper=gap_hi / n,
        headroom_pp=100 * gap_lo / sum(p_counts) if exact else None,
        headroom_pp_lower=100 * gap_lo / sum(p_counts), headroom_pp_upper=100 * gap_hi / sum(p_counts),
        equal_competitor_protected_frames=matched_frames,
        equal_competitor_headroom_frames=(matched_lo / len(matched_limits)
                                         if matched_limits and matched_exact else None),
        equal_competitor_headroom_pp=(100 * matched_lo / matched_frames
                                     if matched_frames and matched_exact else None),
        equal_competitor_headroom_pp_lower=100 * matched_lo / matched_frames if matched_frames else None,
        equal_competitor_headroom_pp_upper=100 * matched_hi / matched_frames if matched_frames else None,
    )
    return result


def summarize_cell(record):
    job = record["job"]
    records = record["seeds"]
    for ms in WINDOWS:
        by_level = {}
        limit = record["windows"][str(ms)]
        for level in LEVELS:
            names = [name for name, policy in record["panel"].items() if policy["level"] == level]
            rows = [summarize_policy(records, name, ms, limit) for name in names]
            # Same fixed candidate is compared in both arms. Ties preserve
            # competitor performance first, then the protected cutover count.
            by_level[level] = min(rows, key=lambda row: (
                row["lost_frames_per_cutover"], -row["cutover_competitor_met"],
                -row["cutover_protected_met"], row["policy"]))
        reference = by_level["I1"]
        row = dict(
            cell_id=identity(record["design"])[:16],
            **{k: v for k, v in job.items() if k != "parameters"},
            generator_parameters=json.dumps(job["parameters"], sort_keys=True),
            pilot=record["design"]["pilot"],
            window_ms=ms, window_start_slot=limit[0], window_end_slot_inclusive=limit[1],
            seed_count=len(records), seed_ids=" ".join(str(r["seed"]) for r in records),
            protected_window_frames=reference["protected_window_frames"],
            competitor_window_frames=reference["competitor_window_frames"],
            protected_frames_per_seed=" ".join(map(str, reference["protected_frames_per_seed"])),
            competitor_frames_per_seed=" ".join(map(str, reference["competitor_frames_per_seed"])),
            mean_protected_frames_per_seed=mean(reference["protected_frames_per_seed"]),
            mean_competitor_frames_per_seed=mean(reference["competitor_frames_per_seed"]),
            target_load_attainable_pairs=sum(r["target_load_attainable"] for r in records),
            cpu_seconds=record["cpu_seconds"], wall_seconds=record["wall_seconds"],
        )
        for level, result in by_level.items():
            prefix = level.lower().replace("+", "_")
            row.update({f"{prefix}_{key}": value for key, value in result.items()
                        if key not in {"protected_frames_per_seed", "competitor_frames_per_seed",
                                       "protected_window_frames", "competitor_window_frames"}})
        yield row


def markdown(rows):
    yield "**Người thực hiện** Codex (job M6, theo brief do Claude soạn). Tác giả chưa đọc."
    yield ""
    yield "# E3 screening · Cửa sổ quanh cutover"
    yield ""
    yield ("Tính từ raw từng seed. Mỗi ô policy ghi **mất protected/ca** "
           "và **competitor met control → cutover** (tổng theo seed). "
           "Số âm biểu thị cutover có thêm frame đúng hạn.")
    yield ""
    yield ("| Cấu hình | Generator | Tải / rivals | W (ms) | Seed | Protected / competitor offered mỗi nhánh | "
           "I0 | I0+C | I1 | I2 | E | Oracle mất tại sàn I1 | Headroom I1 (frame; điểm %) |")
    yield ("|---|---|---:|---:|---:|---:|---|---|---|---|---|---|---|")

    def estimate(row, metric):
        value = row[f"i1_{metric}"]
        if value is not None:
            return f"{value:.3f}"
        return f"[{row[f'i1_{metric}_lower']:.3f}, {row[f'i1_{metric}_upper']:.3f}] cận"

    for row in rows:
        values = [row["regime"], f"{row['generator']} {row['variant']}", f"{row['load']} / {row['competitors']}",
                  row["window_ms"], row["seed_count"],
                  f"{row['protected_window_frames']} / {row['competitor_window_frames']} "
                  f"(mean {row['mean_protected_frames_per_seed']:.2f} / {row['mean_competitor_frames_per_seed']:.2f})"]
        for prefix in ("i0", "i0_c", "i1", "i2", "e"):
            values.append(f"{row[f'{prefix}_lost_frames_per_cutover']:.3f}; "
                          f"{row[f'{prefix}_control_competitor_met']} → {row[f'{prefix}_cutover_competitor_met']}")
        values.extend((estimate(row, "oracle_lost_frames_per_cutover")
                       if row["i1_oracle_lost_frames_per_cutover"] is not None else
                       f"[{row['i1_oracle_lost_frames_lower']:.3f}, {row['i1_oracle_lost_frames_upper']:.3f}] cận",
                       f"{estimate(row, 'headroom_frames')}; {estimate(row, 'headroom_pp')}"))
        yield "| " + " | ".join(map(str, values)) + " |"

    yield ""
    yield ("Oracle dùng sàn competitor mà policy đạt ở từng nhánh. CSV ghi kết quả riêng cho tập cặp "
           "có cùng số competitor met, số frame từng seed, danh tính policy, oracle từng mức và nguyên nhân miss. "
           "Chẩn đoán channel là thiếu dung lượng "
           "khi một UE được toàn cell trong mô hình nới lỏng, gồm cả slot TDD không DL.")
    yield ""
    yield "## Protected met ở control và missed ở cutover theo nguyên nhân"
    yield ""
    yield "| Cấu hình | Generator | Tải / rivals | W (ms) | I0 | I0+C | I1 | I2 | E |"
    yield "|---|---|---:|---:|---:|---:|---:|---:|---:|"
    for row in rows:
        values = [row["regime"], f"{row['generator']} {row['variant']}", f"{row['load']} / {row['competitors']}",
                  row["window_ms"]]
        values += ["/".join(str(row[f"{prefix}_new_miss_{cause}"]) for cause in CAUSES.values())
                   for prefix in ("i0", "i0_c", "i1", "i2", "e")]
        yield "| " + " | ".join(map(str, values)) + " |"
    yield ""
    yield "Thứ tự trong mỗi ô là source expiry / RAN queue hoặc scheduling / channel / path-delay."


def read_records(folder, expected=None):
    records = {}
    fingerprints = set()
    for path in sorted(folder.rglob("*.json")):
        record = json.loads(path.read_text())
        design = record["design"]
        key = identity(design)
        if key in records:
            raise ValueError(f"Duplicate cell {path}")
        if (record["job"] != design["job"] or
                [r["seed"] for r in record["seeds"]] != design["seeds"] or
                not path.stem.endswith(key[:16])):
            raise ValueError(f"Raw cell does not match recorded design: {path}")
        records[key] = record
        fingerprints.add(record["fingerprint"])
    if not records or len(fingerprints) != 1:
        raise ValueError("No raw cells or mixed implementation fingerprints")
    if expected is not None:
        keys = {identity(json.loads(line)) for line in expected.read_text().splitlines() if line.strip()}
        if keys != records.keys():
            raise ValueError(f"Manifest mismatch: {len(keys - records.keys())} missing, "
                             f"{len(records.keys() - keys)} unexpected")
    elif len({(r["design"]["pilot"], tuple(r["design"]["seeds"])) for r in records.values()}) != 1:
        raise ValueError("Mixed pilot/production or mixed seed cohorts")
    return sorted(records.values(), key=lambda r: (r["job"]["regime"], r["job"]["generator"],
                                                    r["job"]["variant"], r["job"]["load"],
                                                    r["job"]["competitors"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=ROOT / "pilot")
    parser.add_argument("--out", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path)
    args = parser.parse_args()
    records = read_records(args.raw, args.manifest)
    rows = [row for record in records for row in summarize_cell(record)]
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "screen_summary.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.out / "screen_summary.md").write_text("\n".join(markdown(rows)) + "\n")
    print(f"{len(records)} cells, {len(rows)} cell-window rows")


if __name__ == "__main__":
    main()

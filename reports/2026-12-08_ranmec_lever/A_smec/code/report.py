"""Build the report tables and prose totals from regenerated audit results."""
from collections import Counter
from pathlib import Path
from string import Template

from measurements import FAMILIES, OUT, SETTINGS

ORACLES = {
    "per_request_independent_draws": "Từng request, lượt rút độc lập",
    "per_request_frame_aligned": "Từng request, ghép frame ID",
    "per_window_frame_aligned": "Theo cửa sổ",
}
SAMPLES = {"span_missing_miss": "Thiếu = trượt", "both_observed_only": "Có phản hồi cả hai"}
POLICIES = {"less_loaded": "Tải thấp", "always_other": "Tải cao",
            "uniform_random_expected": "Random", "round_robin": "Round robin",
            "ewma_1": "EWMA 1", "ewma_5": "EWMA 5", "ewma_20": "EWMA 20"}


def number(value, decimals=0):
    if value is None:
        return "—"
    return f"{value:,.{decimals}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def percentage(value):
    return number(value, 2) + "%"


def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |",
                      *("| " + " | ".join(map(str, row)) + " |" for row in rows)])


def quantiles(row, prefix):
    return "/".join(number(row[f"{prefix}_p{p}_ms"], 1) for p in (50, 95, 99)) if row[f"{prefix}_n"] else "—"


def decomposition_table(decomposition):
    examples = (("ar", "Dallas", "nostress", FAMILIES[1]), ("ar", "Dallas", "sm-60", FAMILIES[1]),
                ("ar", "Dallas", "busy", FAMILIES[0]), ("ss", "Dallas", "nostress", FAMILIES[1]),
                ("ss", "Dallas", "cpu-40", FAMILIES[1]), ("ss", "Dallas", "busy", FAMILIES[0]),
                ("ss", "Nanjing", "nostress", FAMILIES[1]), ("ss", "Seoul", "nostress", FAMILIES[1]))
    by_key = {(r["app"], r["city"], r["condition"], r["study"]): r for r in decomposition}
    rows = []
    for key in examples:
        row = by_key[key]
        attributed = row["attributable_miss_n"]
        shares = " / ".join(number(row[f"{category}_pct"], 1) for category in
                            ("compute_only", "network_only", "both", "neither")) if attributed else "—"
        latency = [quantiles(row, prefix) for prefix in ("e2e", "processing", "inference_joined", "network")]
        rows.append([row["app"].upper(), row["city"], row["condition"],
                     f'{number(row["miss_n"])}/{number(row["e2e_n"])} ({percentage(row["miss_pct"])})',
                     *latency, number(attributed), shares])
    return table(["App", "Thành phố", "Tải", "Trượt / E2E", "E2E", "Processing", "Inference", "Network",
                  "Miss ghép được", "Chỉ compute / chỉ network / cả hai / không bên nào (%)"], rows)


def scheduler_table(choices):
    rows = []
    for row in choices:
        if row["decision"] != "scheduler":
            continue
        values = [percentage(row[name]) for name in ("Default", "Tutti", "ARMA", "SMEC")]
        gain = row["SMEC"] - max(row[name] for name in ("Default", "Tutti", "ARMA"))
        rows.append([row["workload"], row["app"].upper(), *values, number(gain, 2),
                     percentage(100 - row["SMEC"])])
    return table(["Workload", "App", "Default", "Tutti", "ARMA", "SMEC",
                  "SMEC − baseline mạnh nhất (pp)", "Trượt còn lại với SMEC"], rows)


def early_drop_table(choices):
    rows = [[r["workload"], r["app"].upper(), percentage(r["SMEC"]),
             percentage(r["SMEC w/o early drop"]), number(r["on_minus_off_pp"], 2), number(r["gap_pp"], 2)]
            for r in choices if r["decision"] == "early_drop"]
    return table(["Workload", "App", "Bật", "Tắt", "Bật − tắt (pp)", "Oracle − luôn bật (pp)"], rows)


def gap_ci(row):
    return ("+" if row["oracle_minus_best_pp"] > 0 else "") + number(row["oracle_minus_best_pp"], 2) + (
        f' [{number(row["window_bootstrap_lo_pp"], 2)} đến {number(row["window_bootstrap_hi_pp"], 2)}]')


def selection_table(replay):
    rows = []
    for sample, sample_label in SAMPLES.items():
        for oracle, label in ORACLES.items():
            windows = SETTINGS["bootstrap_window_seconds"] if oracle == "per_window_frame_aligned" else [1]
            for seconds in windows:
                scores = [r for r in replay if (r["sample"], r["oracle"], r["window_s"]) == (sample, oracle, seconds)]
                row = max(scores, key=lambda r: r["oracle_minus_best_pp"])
                rows.append([sample_label, label, seconds,
                             f'{row["app"].upper()} {row["city"]} {row["arm_a"]} ↔ {row["arm_b"]}',
                             f'{number(row["n"])} / {row["windows"]} / {row["paired_runs"]}',
                             f'{POLICIES[row["best_simple"]]} {percentage(row["best_simple_pct"])}',
                             percentage(row["oracle_met_pct"]), gap_ci(row),
                             f'{sum(r["screening_point_result"] == "KEEP" for r in scores)}/{len(scores)}'])
    return table(["Mẫu", "Oracle", "Bootstrap (s)", "Cặp có gap lớn nhất",
                  "Vị trí frame / cửa sổ / cặp run", "Baseline tốt nhất", "Oracle đạt",
                  "Gap (pp) [CI 95%]", "Cặp ≥ ngưỡng"], rows)


def dallas_policies(replay):
    row = next(r for r in replay if
               (r["city"], r["arm_a"], r["arm_b"], r["window_s"], r["sample"], r["oracle"])
               == ("Dallas", "cpu-20", "cpu-30", 1, "span_missing_miss", "per_window_frame_aligned"))
    return ", ".join(f'{label} {percentage(row[name + "_pct"])}' for name, label in POLICIES.items())


def write_report(logs, decomposition, pipeline, replay, choices, backup, without_backup_frames,
                 without_backup_replay):
    template = Template(Path(__file__).with_name("report_template.md").read_text())
    e2e_logs = {log.digest: log for log in logs if log.kind == "e2e"}
    counts = Counter(log.digest for log in logs)
    busy = []
    for app in ("ar", "ss"):
        rows = [r for r in pipeline if r["app_folder"] == app]
        join = "–".join(number(f(r["attributable_miss_n"] for r in rows)) for f in (min, max))
        network = "–".join(percentage(f(r["network_fixable_incl_both_pct"] for r in rows))
                           for f in (min, max))
        busy.append(f'{app.upper()} {network} trên {join} miss ghép được mỗi stream')
    ar_stress = [r["miss_pct"] for r in decomposition if r["condition"] == "sm-60"]
    ss_stress = [r["miss_pct"] for r in decomposition if r["condition"] == "cpu-40"]
    e2e_stress = [r["miss_pct"] for r in decomposition if r["app"] == "ar" and
                  r["condition"] == "nostress" and r["study"] == FAMILIES[1]]
    ar_scores = [r for r in replay if r["app"] == "ar" and r["study"] == FAMILIES[1]]
    pair_counts = Counter((r["study"], r["app"]) for r in replay if r["sample"] == "span_missing_miss"
                          and r["oracle"] == "per_window_frame_aligned" and r["window_s"] == 1)
    ss_policies = [r for r in replay if r["app"] == "ss" and r["oracle"] == "per_window_frame_aligned"]
    all_window_policies = [r for r in replay if r["oracle"] == "per_window_frame_aligned"]
    iid = [r for r in replay if r["app"] == "ss" and r["oracle"] == "per_request_independent_draws"]
    max_window = max(ss_policies, key=lambda r: r["oracle_minus_best_pp"])
    five_window = max((r for r in all_window_policies if r["window_s"] == 5),
                      key=lambda r: r["oracle_minus_best_pp"])
    max_iid = max(iid, key=lambda r: r["oracle_minus_best_pp"])
    best_iid_by_mode = next(r for r in iid if r["sample"] == "span_missing_miss" and r["window_s"] == 1
                            and (r["city"], r["arm_a"], r["arm_b"]) ==
                            (max_iid["city"], max_iid["arm_a"], max_iid["arm_b"]))
    scheduler = [r for r in choices if r["decision"] == "scheduler"]
    early_drop = [r for r in choices if r["decision"] == "early_drop"]
    backup_latency = [delay for frames in without_backup_frames.values() for delay in frames.values()]
    values = dict(
        threshold=SETTINGS["kill_threshold_pp"], seed=SETTINGS["bootstrap_seed"],
        replicates=number(SETTINGS["bootstrap_replicates"]), log_count=number(len(logs)),
        overlapping_files=number(sum(v - 1 for v in counts.values())),
        unique_e2e=number(sum(len(log.values(0, earliest=True)) for log in e2e_logs.values())),
        equal_count=number(sum(r["exactly_at_slo_n"] for r in decomposition)),
        condition_rows=len(decomposition), joined_count=number(sum(r["joined_n"] for r in decomposition)),
        miss_count=number(sum(r["miss_n"] for r in decomposition)),
        miss_attributed=number(sum(r["attributable_miss_n"] for r in decomposition)),
        inference_joined=number(sum(r["inference_joined_n"] for r in decomposition)),
        busy_pipeline="; ".join(busy), pipeline_count=len(pipeline),
        ar_stress_range=f'{percentage(min(ar_stress))}–{percentage(max(ar_stress))}',
        ss_stress_range=f'{percentage(min(ss_stress))}–{percentage(max(ss_stress))}',
        ar_unstressed_range=f'{percentage(min(e2e_stress))}–{percentage(max(e2e_stress))}',
        headroom_rows=len(replay), pairs=sum(pair_counts.values()),
        backup_name=backup.path.name, backup_n=number(len(backup.values(0, earliest=True))),
        without_backup_n=number(len(backup_latency)),
        without_backup_misses=number(sum(delay > SETTINGS["slo_ms"]["ss"] for delay in backup_latency)),
        without_backup_gap=number(max(r["oracle_minus_best_pp"] for r in without_backup_replay
                                      if r["oracle"] == "per_window_frame_aligned"), 2),
        ar_pairs=pair_counts[FAMILIES[1], "ar"], ss_pairs=pair_counts[FAMILIES[1], "ss"],
        ar_max=number(max(r["oracle_minus_best_pp"] for r in ar_scores), 2),
        ss_max_window_1=number(max_window["oracle_minus_best_pp"], 2),
        max_window_5=number(five_window["oracle_minus_best_pp"], 2),
        max_window_5_n=number(five_window["n"]), max_window_1_n=number(max_window["n"]),
        upper_ci_screen=number(max(r["window_bootstrap_hi_pp"] for r in all_window_policies), 2),
        iid_span=number(best_iid_by_mode["oracle_minus_best_pp"], 2),
        iid_span_n=number(best_iid_by_mode["n"]), iid_max=number(max_iid["oracle_minus_best_pp"], 2),
        iid_max_n=number(max_iid["n"]), iid_ci=gap_ci(max_iid),
        scheduler_cells=len(scheduler), scheduler_max=number(max(r["gap_pp"] for r in scheduler), 2),
        early_drop_max=number(max(r["gap_pp"] for r in early_drop), 2),
        decomposition_table=decomposition_table(decomposition), scheduler_table=scheduler_table(choices),
        headroom_table=selection_table(replay), early_drop_table=early_drop_table(choices),
        dallas_policies=dallas_policies(replay),
    )
    (OUT / "REPORT.md").write_text(template.substitute(values))

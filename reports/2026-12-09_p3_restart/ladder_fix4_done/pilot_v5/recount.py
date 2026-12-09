"""Đếm lại L_FIX4 từ raw gzip, tiếp nối pilot v4. Codex, 09/12/2026."""

import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import gzip
from itertools import product
import json
from math import isclose
from pathlib import Path
from statistics import mean


RADIO = ((3, 0), (3, 40), (4, 40), (5, 100), (3, 80), (3, 160), (3, 256), (3, 320))
WIDE = RADIO + tuple(r for r in product((3, 4, 5), (0, 40, 100, 80, 128, 160, 256, 320)) if r not in RADIO)
GRID = {
    "L0": WIDE, "L1": WIDE,
    "L2": tuple((*r, i) for r, i in product(RADIO, (1, 2, 3))),
    "L3": tuple((*r, i) for r, i in product(RADIO, (50, 100, 200))),
    "L4": WIDE, "L1-ew": WIDE,
    "REF": tuple((*r, 20 if r == (4, 40) and rule == "anchor_timer" else h, rule) for r, (h, rule) in
                 product(RADIO, ((0, "ready"), (80, "first"), (0, "anchor_timer")))),
    "L5": tuple((*r, mu) for r, mu in product(RADIO, (1.5, 3, 10))),
    "L5-coord": tuple((*r, mu) for r, mu in product(RADIO, (1.5, 3, 10))),
}
OPTIONS = tuple((arm, k) for arm, grid in GRID.items() for k in grid)
ORDER = {key: i for i, key in enumerate(OPTIONS)}
PUBLISHED = ("L0", "L1", "L2", "L3", "L4", "L5")
BRANCHES = ("correct", "wrong")
WINDOWS = (100, 200)
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
ORACLE = "copy-based oracle"
EXTENDED = "extended oracle"
ORACLE_KINDS = {ORACLE: "copy_based_oracle", EXTENDED: "extended_oracle"}
CELLS = dict(sourced_profiles=324, extended_sensitivity=21,
             emp_model_sensitivity=110, sim_model_sensitivity=330)


def require(condition, context):
    if not condition:
        raise ValueError(context)


def insert(mapping, key, value):
    require(key not in mapping, ("trùng khóa raw", key))
    mapping[key] = value


def read_raw(path):
    groups = defaultdict(dict)
    with gzip.open(path, "rt", encoding="utf-8") as source:
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind in ("cell", "tuned"):
                insert(groups, kind, row)
                continue
            key = row["split"], row["seed"]
            if kind != "episode":
                key = (*key, row["branch"])
            if kind in ("candidate", "input_sensitivity", *ORACLE_KINDS.values()):
                key = (*key, row["window_ms"])
            if kind == "input_sensitivity":
                key = (*key, row["input_scale"])
            if kind == "candidate":
                insert(groups[kind].setdefault(key, {}), (row["arm"], tuple(row["knobs"])), row)
            else:
                insert(groups[kind], key, row)
    return groups


def select(choices, episodes, weights):
    def ordering(key):
        met = sum(weights[branch] * scores[key]["met"] for branch, scores in episodes)
        rival = sum(weights[branch] * scores[key]["rival_met"] for branch, scores in episodes)
        return -met, -rival, ORDER[key]

    return min(choices, key=ordering)


def check_row(row, reference, cfg):
    plan = row["plan"]
    require(row["offered"] == reference["offered"] > 0, "cohort protected đổi")
    require(row["rival_offered"] == reference["rival_offered"] > 0, "cohort rival đổi")
    require(row["rival_reference_met"] == reference["rival_met"], "mốc rival sai")
    for field in ("", "rival_"):
        require(0 <= row[field + "met"] <= row[field + "offered"], "số frame ngoài miền")
    require(isclose(row["state_mb"] + row["replay_input_mb"], plan["copied_mb"])
            and plan["copied_mb"] >= row["wrong_mb"] == plan["wrong_mb"] >= 0,
            "state hoặc byte nhầm đích sai")
    require(min(row["path_bytes"], row["fifo_bytes"]) >= 0, "byte payload âm")
    counted = row["state_mb"] + row["replay_input_mb"] + (row["path_bytes"] + row["fifo_bytes"]) / 1_000_000
    require(isclose(counted, row["inter_edge_mb"]), "tổng byte sai")
    replay_mb = sum(x[2] for x in plan["input_transfers"]) / 1_000_000
    require(isclose(replay_mb, row["replay_input_mb"], abs_tol=1e-8), "lịch FIFO input lệch")
    require(isclose(row["state_mb"], sum(x[1] for x in plan["state_transfers"]),
                    abs_tol=1e-8), "lịch truyền state và tổng byte lệch")
    freeze = 0 if plan["early_freeze"] is None else (plan["early_freeze"][1] - plan["early_freeze"][0]) / 2
    require(row["early_freeze_ms"] == freeze, "freeze sớm sai")
    require(row["service_freeze_ms"] == (plan["end_break"] - plan["commit"]) / 2, "freeze sai")
    resync = plan["resync"]
    archive = 0 if resync is None else resync["archive_mb"] + resync["wrong_archive_mb"]
    require(isclose(row["archive_mb"], archive), "archive sai")
    hint = plan["hint_slot"]
    expected_hint = None if hint is None else (plan["ho"] - hint) / 2
    require(row["actual_hint_lead_ms"] == expected_hint and (hint is None or hint < plan["ho"]), "lead sai")
    expected = None if row["copy_duration_ms"] is None else max(0, (plan["end_break"] - plan["ho"]) / 2)
    require(row["blocking_ms"] == expected, "blocking sai")
    if row["kind"] == "candidate" and row["arm"] == "L3":
        require(row["target_met"] == (row["copy_duration_ms"] <= row["knobs"][-1]),
                "target MOSE sai")


def audit_cell(path, summary, totals, counts, times):
    groups = read_raw(path)
    header = groups["cell"]
    cell, cfg, region = header["cell"], header["configuration"], header["region"]
    require(path.name == cell + ".jsonl.gz", cell)
    counts["cells"] += 1
    counts["main_cells"] += region == "sourced_profiles"
    accuracy = Fraction(str(cfg["accuracy"]))
    require(accuracy == {"misc": Fraction(924, 1000), "driving": Fraction(929, 1000),
                         "train": Fraction(977, 1000)}[cfg["trace_class"]], "trọng số sai")
    weights = {"correct": accuracy, "wrong": 1 - accuracy}
    episode_keys = set(product(("train",), TRAIN)) | set(product(("pilot",), PILOT))
    candidates = groups["candidate"]
    oracle, extended = (groups[kind] for kind in ORACLE_KINDS.values())
    require(groups["episode"].keys() == episode_keys, (cell, "seeds"))
    require(groups["branch"].keys() == {(*key, b) for key in episode_keys for b in BRANCHES}, "branches")
    require(candidates.keys() == {(*key, b, w) for key in episode_keys for b, w in product(BRANCHES, WINDOWS)}, cell)
    require(oracle.keys() == extended.keys() == set(product(("pilot",), PILOT, BRANCHES, WINDOWS)), cell)
    require(groups["input_sensitivity"].keys() == set(product(("pilot",), PILOT, BRANCHES, WINDOWS, (.5, 2.))), cell)
    require(groups["sanity"].keys() == groups["extended_sanity"].keys() == set(product(("pilot",), PILOT, BRANCHES)), cell)
    require(len({row["radio_sha256"] for row in groups["episode"].values()}) == len(episode_keys),
            (cell, "chữ ký radio trùng giữa seed"))
    for (split, seed), row in groups["episode"].items():
        times[region, split].append(row["cpu_s"])
        times[cell, split].append(row["cpu_s"])
        counts[split + "_episodes"] += 1
        features = row["observations"]
        require(len(features) == len(OPTIONS), "thiếu đặc trưng cấu hình")
        counts[split + "_rlf_forced_reference"] += features["L0:3/0"]["rlf_forced"]
        counts[split + "_rlf_forced_any"] += any(v["rlf_forced"] for v in features.values())
        for branch in BRANCHES:
            require(Fraction(str(groups["branch"][split, seed, branch]["weight"])) == weights[branch],
                    "trọng số raw sai")
            counts[split + "_branches"] += 1

    train = [(branch, candidates["train", seed, branch, 200]) for seed, branch in product(TRAIN, BRANCHES)]
    tuned = {arm: select(((arm, knobs) for knobs in grid), train, weights) for arm, grid in GRID.items()}
    for arm, timer in (("REF-A3", False), ("REF-timer", True)):
        tuned[arm] = select((("REF", k) for k in GRID["REF"] if (k[-1] == "anchor_timer") == timer),
                            train, weights)
    tuned["L5-fixed-3x"] = select((("L5", k) for k in GRID["L5"] if k[-1] == 3), train, weights)
    tuned["train_selected_best_published"] = select((tuned[arm] for arm in PUBLISHED), train, weights)
    saved = {arm: (original, tuple(knobs)) for arm, (original, knobs) in groups["tuned"]["configurations"].items()}
    require(tuned == saved, (cell, tuned, saved))
    counts["train_choices"] += len(tuned)
    for (split, seed, branch, window), scores in candidates.items():
        require(scores.keys() == set(OPTIONS), "thiếu cấu hình")
        ref = scores[("L1", WIDE[0]) if split == "train" else tuned["L1"]]
        paired = candidates[split, seed, "correct", window]
        for key, row in scores.items():
            check_row(row, ref, cfg)
            require(row["offered"] == paired[key]["offered"] and row["plan"]["ho"] == paired[key]["plan"]["ho"],
                    "hai nhánh khác cohort hoặc HO")
            counts["candidate_rows"] += 1
        if split == "pilot":
            o = oracle[split, seed, branch, window]
            e = extended[split, seed, branch, window]
            check_row(o, ref, cfg)
            check_row(e, ref, cfg)
            for scale in (.5, 2.):
                probe = groups["input_sensitivity"][split, seed, branch, window, scale]
                check_row(probe, ref, cfg)
                require(probe["plan"]["resync"]["input_scale"] == scale, "input scale")
                counts["input_sensitivity_rows"] += 1
            sanity = groups["sanity"][split, seed, branch]
            i = WINDOWS.index(window)
            require(sanity["upper_bound"][i] == o["oracle_upper_bound"]
                    and sanity["exact"][i] == o["oracle_exact"]
                    and sanity["actions"] == sanity["scored"] + sanity["pruned"] + sanity["unresolved"],
                    "chứng nhận oracle")
            copy = [r["met"] for (arm, _), r in scores.items() if arm not in ("L5", "L5-coord")]
            l5 = [r["met"] for (arm, _), r in scores.items() if arm == "L5"]
            require(max(copy) <= o["met"] <= o["oracle_upper_bound"] <= o["offered"],
                    "dominance hoặc upper bound sai")
            require(o["oracle_exact"] == (o["oracle_upper_bound"] == o["met"]), "exact sai")
            certificate = groups["extended_sanity"][split, seed, branch]
            require(e["met"] == max(o["met"], *l5)
                    and e["oracle_upper_bound"] == max(o["oracle_upper_bound"], *l5)
                    and max(*copy, *l5) <= e["met"] <= e["oracle_upper_bound"] <= e["offered"]
                    and certificate["upper_bound"][i] == e["oracle_upper_bound"]
                    and certificate["exact"][i] == e["oracle_exact"] == (e["oracle_upper_bound"] == e["met"]),
                    "oracle mở rộng sai")
            counts["copy_dominance"] += len(copy)
            counts["extended_dominance"] += len(copy) + len(l5)
            counts["l5_dominance"] += len(l5)
            counts["oracle_windows"] += 1
            counts["exact_windows"] += o["oracle_exact"]
            counts["extended_exact_windows"] += e["oracle_exact"]
            counts["extended_l5_wins"] += e["met"] > o["met"]

    panel = "main" if region == "sourced_profiles" else "sensitivity"
    for w in WINDOWS:
        pilot = [(b, candidates["pilot", seed, b, w]) for seed, b in product(PILOT, BRANCHES)]
        picks = dict(tuned)
        picks.update({"L1@L4-radio": ("L1", tuned["L4"][1]), "L1-ew@L4-radio": ("L1-ew", tuned["L4"][1])})
        for name, arms in (("hindsight_best_stage1", PUBLISHED[:3]), ("hindsight_best_stage2", PUBLISHED[:4]),
                           ("hindsight_best_stage3", PUBLISHED[:5]),
                           ("hindsight_best_published_on_pilot", PUBLISHED)):
            picks[name] = select([tuned[arm] for arm in arms], pilot, weights)
        picks[ORACLE] = None
        picks[EXTENDED] = None
        for name, key in picks.items():
            for branch in ("weighted", *BRANCHES):
                branches = BRANCHES if branch == "weighted" else (branch,)
                observed = Counter()
                for seed, b in product(PILOT, branches):
                    p = weights[b] if branch == "weighted" else 1
                    o = oracle["pilot", seed, b, w]
                    e = extended["pilot", seed, b, w]
                    row = ({ORACLE: o, EXTENDED: e}[name] if key is None
                           else candidates["pilot", seed, b, w][key])
                    for metric in ("met", "offered", "early_freeze_ms", "service_freeze_ms",
                                   "inter_edge_mb", "wrong_mb", "archive_mb", "replay_input_mb"):
                        observed[metric] += p * Fraction(str(row[metric]))
                    if row["blocking_ms"] is not None:
                        observed["blocking_total"] += p * Fraction(str(row["blocking_ms"]))
                        observed["migrating_handovers"] += p
                    observed["menu_oracle_met"] += p * o["met"]
                    observed["oracle_upper_bound"] += p * o["oracle_upper_bound"]
                    observed["extended_oracle_met"] += p * e["met"]
                    observed["extended_oracle_upper_bound"] += p * e["oracle_upper_bound"]
                observed["blocking_total"] += 0
                observed["migrating_handovers"] += 0
                observed["episodes"] = len(PILOT)
                saved = summary.pop((cell, name, w, branch))
                avg = ("early_freeze_ms", "service_freeze_ms", "inter_edge_mb", "wrong_mb", "archive_mb", "replay_input_mb")
                for key_metric, value in observed.items():
                    if key_metric != "blocking_total":
                        expected = value / len(PILOT) if key_metric in avg else value
                        require(isclose(float(saved[key_metric]), expected, abs_tol=1e-9),
                                (cell, branch, name, key_metric))
                migrating = observed["migrating_handovers"]
                require(isclose(float(saved["blocking_ms"]), observed["blocking_total"] / migrating, abs_tol=1e-9)
                        if migrating else saved["blocking_ms"] == "", (cell, branch, name, "blocking_ms"))
                counts["summary_rows"] += 1
                totals[panel, w, branch, name].update(observed)


def compare_inputs(previous, current, output):
    """Compare CRN fingerprints and rederive exact transitions by episode and branch."""
    fields = ("anchor", "reference_ho", "radio_sha256", "input_sha256", "attainable")
    rows, checked = [], 0
    files = sorted((previous / "raw").glob("*.jsonl.gz"))
    require({p.name for p in files} == {p.name for p in (current / "raw").glob("*.jsonl.gz")}, "cell drift")
    for path in files:
        old, new = read_raw(path), read_raw(current / "raw" / path.name)
        for key, episode in old["episode"].items():
            require(all(episode[f] == new["episode"][key][f] for f in fields), (path.name, key))
            checked += 1
        for kind in ORACLE_KINDS.values():
            for (_, seed, branch, window), current_row in sorted(new[kind].items()):
                old_row = old[kind]["pilot", seed, branch, window]
                rows.append(dict(cell=new["cell"]["cell"], oracle=kind, seed=seed, branch=branch,
                                 window_ms=window, offered=current_row["offered"],
                                 **{f"{f}_{v}": row[f] for f in ("choice", "met", "oracle_upper_bound",
                                                                "oracle_exact")
                                    for v, row in (("v4", old_row), ("v5", current_row))}))
    write_csv(output / "certificates_v4_v5.csv", rows)
    return checked


def write_csv(path, rows):
    with path.open("w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def timing_projection(pilot, extra, output):
    times = []
    for directory in (pilot, extra):
        with (directory / "timing.csv").open() as source:
            for row in csv.DictReader(source):
                raw = directory / "raw" / (row["cell"] + ".jsonl.gz")
                with gzip.open(raw, "rt") as stream:
                    episodes = [r for line in stream if (r := json.loads(line))["kind"] == "episode"]
                train, evaluated = ([r["cpu_s"] for r in episodes if r["split"] == key]
                                    for key in ("train", "pilot"))
                require((len(train), len(evaluated)) == (10, 2), row["cell"])
                times.append(dict(**row, train_cpu_s_per_episode=mean(train),
                                  pilot_cpu_s_per_episode=mean(evaluated)))
    require(len({r["cell"] for r in times}) == len(times) == 30, "cần 30 cell timing khác nhau")
    start = max(float(r["start_s"]) for r in times)
    first_finish = min(float(r["end_s"]) for r in times)
    require(start < first_finish, "30 worker chưa cùng chạy")
    write_csv(output / "episode_cost.csv", times)
    projection = []
    for panel, regions in (("main_carmap", ("sourced_profiles",)), ("sensitivity", tuple(CELLS)[1:])):
        group_rows = []
        for region in regions:
            sample = [r for r in times if r["region"] == region]
            train = mean(r["train_cpu_s_per_episode"] for r in sample)
            evaluated = mean(r["pilot_cpu_s_per_episode"] for r in sample)
            cell_cpu = mean(float(r["cpu_s"]) for r in sample)
            replay_cpu = 10 * train + 20 * evaluated + cell_cpu - (10 * train + 2 * evaluated)
            n = CELLS[region]
            group_rows.append(dict(panel=panel, region=region, decision_cells=n, measured_cells=len(sample),
                                   mean_cell_cpu_s=cell_cpu, train_cpu_s_per_episode=train,
                                   pilot_cpu_s_per_episode=evaluated, projected_cpu_s=n * replay_cpu,
                                   projected_h_30=n * replay_cpu / (30 * .9 * 3600)))
        projection.extend(group_rows)
        totals = {key: sum(r[key] for r in group_rows)
                  for key in ("decision_cells", "measured_cells", "projected_cpu_s", "projected_h_30")}
        projection.append(dict(panel=panel, region="total", **totals))
    write_csv(output / "decision_projection.csv", projection)
    return dict(workers=30, overlap_seconds=first_finish-start,
                wall_seconds=max(float(r["end_s"]) for r in times) - min(float(r["start_s"]) for r in times),
                worker_cpu_seconds=sum(float(r["cpu_s"]) for r in times))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot", type=Path, help="thư mục replay")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True, help="thư mục replay FIX3 đã snapshot")
    parser.add_argument("--timing-extra", type=Path, required=True)
    args = parser.parse_args()
    print(f"CRN PASS episodes={compare_inputs(args.baseline, args.pilot, args.output)}")
    summary = {}
    for panel in ("main", "sensitivity"):
        with (args.pilot / f"summary_{panel}.csv").open() as source:
            for row in csv.DictReader(source):
                insert(summary, (row["cell"], row["arm"], int(row["window_ms"]), row["branch"]), row)
    totals, counts, times = defaultdict(Counter), Counter(), defaultdict(list)
    for path in sorted((args.pilot / "raw").glob("*.jsonl.gz")):
        audit_cell(path, summary, totals, counts, times)
    require(counts["cells"] == 7 and counts["main_cells"] == 3 and not summary, counts)
    with (args.output / "aggregate.csv").open("w", newline="") as output:
        fields = ("panel", "window_ms", "branch", "arm", "met", "offered", "episodes",
                  "menu_oracle_met", "oracle_upper_bound", "menu_gap_per_ho", "upper_gap_per_ho",
                  "extended_oracle_met", "extended_oracle_upper_bound", "extended_gap_per_ho",
                  "extended_upper_gap_per_ho", "migrating_handovers", "blocking_ms",
                  "early_freeze_ms", "service_freeze_ms", "inter_edge_mb", "wrong_mb", "archive_mb", "replay_input_mb")
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for (panel, w, branch, arm), values in sorted(totals.items()):
            episodes, migrating = values["episodes"], values["migrating_handovers"]
            values = dict(values)
            blocking = values.pop("blocking_total")
            for metric in ("early_freeze_ms", "service_freeze_ms", "inter_edge_mb", "wrong_mb", "archive_mb", "replay_input_mb"):
                values[metric] /= episodes
            writer.writerow(dict(panel=panel, window_ms=w, branch=branch, arm=arm,
                                 **{k: float(v) if isinstance(v, Fraction) else v for k, v in values.items()},
                                 blocking_ms=float(blocking / migrating) if migrating else "",
                                 menu_gap_per_ho=float((values["menu_oracle_met"] - values["met"]) / episodes),
                                 upper_gap_per_ho=float((values["oracle_upper_bound"] - values["met"]) / episodes),
                                 extended_gap_per_ho=float((values["extended_oracle_met"] - values["met"]) / episodes),
                                 extended_upper_gap_per_ho=float((values["extended_oracle_upper_bound"] - values["met"]) / episodes)))
    timing = timing_projection(args.pilot, args.timing_extra, args.output)
    (args.output / "concurrency.json").write_text(json.dumps(timing, indent=2) + "\n")
    (args.output / "recount_counts.json").write_text(json.dumps(counts, indent=2, sort_keys=True) + "\n")
    print(json.dumps(dict(sorted(counts.items())), sort_keys=True))
    print(f"RECOUNT PASS · timing={json.dumps(timing, sort_keys=True)}")


if __name__ == "__main__":
    main()

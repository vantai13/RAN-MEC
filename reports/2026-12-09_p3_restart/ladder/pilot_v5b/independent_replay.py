#!/usr/bin/env python3
import csv
import gzip
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import ceil, isclose
from pathlib import Path

BRANCHES = ("correct", "wrong")
WINDOWS = (100, 200)
TRAIN = tuple(range(18000, 18010))
PILOT = (88100, 88101)
PUBLISHED = ("L0", "L1", "L2", "L3", "L4", "L5")
COPY = {*PUBLISHED[:-1], "L1-ew", "REF"}
MAIN = COPY | {"L5"}
DEEP = "L5-deepface-phase"
COORD = "L5-coord"
BEST = "train_selected_best_published"
ORACLE_COPY = "copy_based_oracle"
ORACLE_EXTENDED = "extended_oracle"
ORACLES = {ORACLE_COPY: "copy-based oracle", ORACLE_EXTENDED: "extended oracle"}
REFERENCE = "L0", (3, 0)

def read_csv(path):
    with path.open(newline="") as source:
        return list(csv.DictReader(source))

def require(condition, *detail):
    if not condition:
        raise AssertionError(detail)

def unique(table, key, row):
    require(key not in table, key)
    table[key] = row

def read_raw(path):
    catalog = defaultdict(dict)
    with gzip.open(path, "rt") as source:
        meta = json.loads(next(source))
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind == "tuned":
                unique(catalog[kind], (), row["configurations"])
                continue
            split, seed = row["split"], row["seed"]
            require(seed in {"train": TRAIN, "pilot": PILOT}[split], path, split, seed)
            key = (seed,)
            if "branch" in row:
                key += (row["branch"],)
            if "window_ms" in row:
                key += (row["window_ms"],)
            if kind == "candidate":
                if key not in catalog[kind]:
                    catalog[kind][key] = {}
                unique(catalog[kind][key], (row["arm"], tuple(row["knobs"])), row)
            else:
                if kind == "input_sensitivity":
                    key += (row["input_scale"],)
                unique(catalog[kind], key, row)
    return meta, catalog

def cold_fit(samples):
    sx = sy = sw = sxx = sxy = 0
    for mb, duration in samples:
        y = duration - 8 * mb
        w = 1 / duration ** 2
        sx += w * mb
        sy += w * y
        sw += w
        sxx += w * mb * mb
        sxy += w * mb * y
    slope = (sw * sxy - sx * sy) / (sw * sxx - sx * sx)
    intercept = (sy - slope * sx) / sw
    require(min(slope, intercept) >= 0)
    return intercept, slope

COLD = {
    "carmap": cold_fit(((2.3, 82.4), (4.3, 134.2), (5.4, 158.9))),
    "emp": cold_fit(((.46, 77), (.71, 89), (.95, 145))),
}
COLD["sim"] = COLD["carmap"]

def verify_phase(row, config, measured):
    trace = row["plan"]["resync"]
    fixed, per_mb = COLD[config["profile"].rstrip("0123456789")]
    rounded = ceil(fixed * 2)
    checkpoint, restore = (360, 340) if measured else (rounded // 2, rounded - rounded // 2)
    begin, end = trace["archive_start"], trace["archive_end"]
    require(begin == trace["checkpoint_end"] == trace["source_start"] + checkpoint, row)
    require(trace["restore_end"] == end + restore, row)
    rate = 1 / (per_mb + 8 / config["bw"])
    require(end - begin == ceil(config["size"] * 2 / rate - 1e-9), row)
    for _start, _amount, budget in row["plan"]["state_transfers"]:
        require(isclose(budget, rate, abs_tol=1e-13, rel_tol=0), row)

def verify_new_vs_old(old, new, counts):
    old_meta, old_raw = old
    new_meta, new_raw = new
    require(old_meta == {**new_meta, "schema": 5})
    diagnostics = {"route_changed_frames", "route_crossing_changed_frames",
                   "old_route_ingress_on_time", "new_route_ingress_on_time"}
    for ep, old_row in old_raw["episode"].items():
        new_row = new_raw["episode"][ep]
        for field in ("anchor", "reference_ho", "radio_sha256", "input_sha256", "attainable"):
            require(old_row[field] == new_row[field], ep, field)
        for key, value in old_row["observations"].items():
            compare = DEEP + key[2:] if key.startswith("L5:") else key
            require(value == new_row["observations"][compare], ep, key)
        counts["Common-random-number episodes"] += 1
    for key, old_rows in old_raw["candidate"].items():
        new_rows = new_raw["candidate"][key]
        for option, old_row in old_rows.items():
            renamed = option[0] == "L5"
            new_row = new_rows[(DEEP, option[1]) if renamed else option]
            require({k: v for k, v in old_row.items() if k not in diagnostics | {"arm"}}
                    == {k: v for k, v in new_row.items() if k not in diagnostics | {"arm"}}, key, option)
            if diagnostics <= old_row.keys() and diagnostics <= new_row.keys():
                require(all(old_row[d] == new_row[d] for d in diagnostics), key, option)
            counts["Deepface vs. v5 L5" if renamed else "Unchanged candidate rows"] += 1
    require(new_raw[ORACLE_COPY] == old_raw[ORACLE_COPY], new_meta["cell"])
    counts["Identical v5 copy oracle rows"] += len(new_raw[ORACLE_COPY])
    require(new_raw["sanity"] == old_raw["sanity"], new_meta["cell"])
    old_tuned = old_raw["tuned"][()]
    new_tuned = new_raw["tuned"][()]
    require(new_tuned[DEEP] == [DEEP, old_tuned["L5"][1]], new_meta["cell"])
    require(all(old_tuned[arm] == new_tuned[arm] for arm in old_tuned
                if arm not in ("L5", "L5-fixed-3x", BEST)), new_meta["cell"])

def label(pick):
    return str(pick[0]) + ":" + "/".join(map(str, pick[1]))

def validate_cell(meta, catalog, summary, headroom, blocking, split_results, counts, *, modern):
    cid, cfg = meta["cell"], meta["configuration"]
    branches = tuple(Fraction(str(catalog["branch"][PILOT[0], b]["weight"])) for b in BRANCHES)
    require(sum(branches) == 1 and branches[0] == Fraction(str(cfg["accuracy"])), cid)
    candidates = catalog["candidate"]
    expected_episodes = {(seed, branch, win) for seed, branch, win in product((*TRAIN, *PILOT), BRANCHES, WINDOWS)}
    require(set(candidates) == expected_episodes, cid)
    order = tuple(candidates[TRAIN[0], BRANCHES[0], WINDOWS[0]])
    by_arm = {arm: tuple(pick for pick in order if pick[0] == arm)
              for arm in MAIN | ({COORD, DEEP} if modern else {COORD})}
    require(len(order) == 24 * len(by_arm) and all(len(rows) == 24 for rows in by_arm.values()))
    require(all(tuple(rows) == order for rows in candidates.values()))
    require(PILOT == tuple(seed for seed, in catalog["episode"] if seed in PILOT), cid)
    require(set(TRAIN) | set(PILOT) == {seed for seed, in catalog["episode"]}, cid)
    for kind in ORACLES:
        require(set(catalog[kind]) == {(seed, branch, w) for seed, branch, w in product(PILOT, BRANCHES, WINDOWS)}, cid, kind)

    def scores(menu, seeds, window):
        totals = {}
        ordinal = {key: index for index, key in enumerate(order)}
        for key in menu:
            rows = [(candidates[seed, b, window][key], p) for seed in seeds for b, p in zip(BRANCHES, branches)]
            totals[key] = (*[sum(p * r[field] for r, p in rows) for field in ("met", "rival_met")], -ordinal[key])
        return max(totals, key=totals.__getitem__)

    menus = dict(by_arm)
    menus["REF-A3"] = [p for p in by_arm["REF"] if p[1][-1] != "anchor_timer"]
    menus["REF-timer"] = [p for p in by_arm["REF"] if p[1][-1] == "anchor_timer"]
    menus["L5-fixed-3x"] = [p for p in by_arm["L5"] if p[1][-1] == 3]
    tuned = {arm: scores(menu, TRAIN, 200) for arm, menu in menus.items()}
    tuned[BEST] = scores([tuned[arm] for arm in PUBLISHED], TRAIN, 200)
    require({k: [a, list(p)] for k, (a, p) in tuned.items()} == catalog["tuned"][()], cid, tuned)
    counts["Recomputed tuned rows"] += len(tuned)

    for (seed, branch, w), rows in candidates.items():
        offered = rows[REFERENCE]["offered"]
        require(all(0 <= r["met"] <= offered == r["offered"] for r in rows.values()))
        require(catalog["branch"][seed, branch]["weight"] == float(branches[BRANCHES.index(branch)]))
        if modern:
            for arm in ("L5", DEEP, COORD):
                for key in by_arm[arm]:
                    verify_phase(rows[key], cfg, arm != "L5")
                    counts["Phase " + arm] += 1
        if seed in TRAIN:
            continue
        for scale in (.5, 2):
            if modern:
                verify_phase(catalog["input_sensitivity"][seed, branch, w, scale], cfg, False)
        copy, extended = [catalog[kind][seed, branch, w] for kind in ORACLES]
        copy_best = max(r["met"] for (a, _), r in rows.items() if a in COPY)
        l5_best = max(rows[p]["met"] for p in by_arm["L5"])
        require(copy_best <= copy["met"] <= copy["oracle_upper_bound"] <= offered)
        require(extended["met"] == max(copy["met"], l5_best), cid, seed, branch, w)
        require(extended["oracle_upper_bound"] == max(copy["oracle_upper_bound"], l5_best), cid, seed, branch, w)
        require(copy["choice"].startswith(("copy-based oracle menu:", *(a + ":" for a in COPY))))
        require(extended["choice"].startswith("L5:") if l5_best > copy["met"] else extended["choice"] == copy["choice"])
        for row in (copy, extended):
            require(row["oracle_exact"] == (row["met"] == row["oracle_upper_bound"]))
        counts["Oracle windows"] += 1
        counts["Extended improves copy"] += extended["met"] > copy["met"]
        counts["Copy exact"] += copy["oracle_exact"]
        counts["Extended exact"] += extended["oracle_exact"]

    def compare(artifact, name, window, view, selection):
        record = artifact.pop((cid, window, view, name))
        choices = dict.fromkeys(option for _, _, _, option in selection)
        require(record["choices"] == " ".join(choices) and record["split"] == "pilot"
                and record["status"] == "OK" and int(record["episodes"]) == len(PILOT), cid, name)
        rows = [(p, r) for _, p, r, _ in selection]
        def metrical(field):
            return sum(p * Fraction(str(r[field])) for p, r in rows)
        metrics = {f: metrical(f) for f in ("met", "offered", "rival_reference_met", "rival_met", "rival_offered")}
        metrics["rlf_count"] = sum(p for p, r in rows if r["rlf"])
        avg_metrics = ("service_freeze_ms", "early_freeze_ms", "inter_edge_mb", "state_mb", "archive_mb",
                       "wrong_mb", "replay_input_mb")
        metrics.update({f: metrical(f) / len(PILOT) for f in avg_metrics})
        metrics["met_per_handover"] = metrics["met"] / len(PILOT)
        metrics["miss_share"] = (metrics["offered"] - metrics["met"]) / metrics["offered"]
        metrics["rival_loss_pp"] = sum(p * Fraction(100 * (r["rival_reference_met"] - r["rival_met"]),
                                                     r["rival_offered"]) for p, r in rows) / len(PILOT)
        migration = sum(p for p, r in rows if r["blocking_ms"] is not None)
        metrics["migrating_handovers"] = migration
        if migration:
            metrics["blocking_ms"] = sum(p * Fraction(str(r["blocking_ms"]))
                                          for p, r in rows if r["blocking_ms"] is not None) / migration
        else:
            require(record["blocking_ms"] == "", cid, name)
        for kind, status, bound, gap, uppergap, exact in (
            (ORACLE_COPY, "menu_oracle_met", "oracle_upper_bound", "oracle_gap_frames", "upper_gap_frames", "oracle_exact"),
            (ORACLE_EXTENDED, "extended_oracle_met", "extended_oracle_upper_bound", "extended_gap_frames",
             "extended_upper_gap_frames", "extended_oracle_exact"),
        ):
            oracle_rows = [(p, catalog[kind][seed, branch, window]) for (seed, branch), p, _, _ in selection]
            metrics[status] = sum(p * r["met"] for p, r in oracle_rows)
            metrics[bound] = sum(p * r["oracle_upper_bound"] for p, r in oracle_rows)
            metrics[gap] = (metrics[status] - metrics["met"]) / len(PILOT)
            metrics[uppergap] = (metrics[bound] - metrics["met"]) / len(PILOT)
            require(record[exact] == str(all(r["oracle_exact"] for _, r in oracle_rows)), cid, name)
        for key, expected in metrics.items():
            require(isclose(float(record[key]), expected, rel_tol=1e-12, abs_tol=1e-10), cid, name, view, key, record[key], expected)

    for window in WINDOWS:
        main = tuple(p for p in order if p[0] in MAIN)
        pure_published = tuple(p for p in order if p[0] in PUBLISHED)
        selected = dict(tuned)
        for stage, arms in (("stage1", PUBLISHED[:3]), ("stage2", PUBLISHED[:4]), ("stage3", PUBLISHED[:5]), ("published_on_pilot", PUBLISHED)):
            selected["hindsight_best_" + stage] = scores([tuned[a] for a in arms], PILOT, window)
        selected["L1@L4-radio"], selected["L1-ew@L4-radio"] = ((a, tuned["L4"][1]) for a in ("L1", "L1-ew"))
        for view in ("weighted", *BRANCHES):
            pairs = tuple(((seed, b), p if view == "weighted" else 1)
                          for seed in PILOT for b, p in zip(BRANCHES, branches) if view == "weighted" or view == b)
            def lookup(picks):
                return [(key, p, candidates[(*key, window)][choice], label(choice))
                        for (key, p), choice in zip(pairs, picks)]
            for name, pick in selected.items():
                compare(summary, name, window, view, lookup([pick] * len(pairs)))
                counts["Independently scored summary rows"] += 1
            for kind, name in ORACLES.items():
                selection = [(key, p, row, row["choice"]) for key, p in pairs
                             if (row := catalog[kind][(*key, window)])]
                compare(summary, name, window, view, selection)
                compare(headroom, name, window, view, selection)
                counts["Independently scored summary rows"] += 1
                counts["Independently scored headroom rows"] += 1
            for name in (BEST, "hindsight_best_published_on_pilot", "REF"):
                compare(headroom, name, window, view, lookup([selected[name]] * len(pairs)))
                counts["Independently scored headroom rows"] += 1
            compare(headroom, "hindsight_best_static", window, view,
                    lookup([scores(main, PILOT, window)] * len(pairs)))
            compare(headroom, "hindsight_best_per_seed", window, view,
                    lookup([scores(main, (key[0],), window) for key, _ in pairs]))
            counts["Independently scored headroom rows"] += 2
        for seed, branch in product(PILOT, BRANCHES):
            rows = candidates[seed, branch, window]
            copy_row, ext_row = (catalog[k][seed, branch, window] for k in ORACLES)
            select_rows = {name: (label(pick), rows[pick]) for name, pick in selected.items()}
            select_rows.update({name: (catalog[kind][seed, branch, window]["choice"],
                                       catalog[kind][seed, branch, window]) for kind, name in ORACLES.items()})
            for name, (choice, raw) in select_rows.items():
                csv_row = blocking.pop((cid, seed, branch, window, name))
                require(csv_row["choice"] == choice, cid, name)
                for field in ("blocking_ms", "service_freeze_ms", "early_freeze_ms", "inter_edge_mb",
                              "wrong_mb", "archive_mb", "replay_input_mb", "actual_hint_lead_ms",
                              "copy_duration_ms", "rounds", "residual_mb", "target_met"):
                    value = raw[field]
                    require((str(value) if value is not None else "") == csv_row[field], cid, name, field)
                counts["Independently scored blocking rows"] += 1
            for mode, menu in (("published", pure_published), ("runner", main)):
                out = split_results.pop((cid, window, mode, seed, branch))
                split_score = scores(menu, PILOT, window)
                episode_score = scores(menu, (seed,), window)
                best_branch = max(menu, key=lambda pick: (rows[pick]["met"], rows[pick]["rival_met"], -order.index(pick)))
                keys = {"t": selected[BEST], "hindsight_t": selected["hindsight_best_published_on_pilot"],
                        "s": split_score, "e": episode_score, "b": best_branch}
                require(all(int(out[f"{k}_met"]) == rows[pick]["met"] and out[f"{k}_choice"] == label(pick)
                            for k, pick in keys.items()), cid, mode, seed, branch, window)
                require(int(out["offered"]) == rows[REFERENCE]["offered"], cid, mode, seed, branch, window)
                for k, row in (("copy", copy_row), ("extended", ext_row)):
                    require(out[f"o_{k}_choice"] == row["choice"] and int(out[f"o_{k}_met"]) == row["met"]
                            and int(out[f"{k}_upper_met"]) == row["oracle_upper_bound"]
                            and out[f"{k}_exact"] == str(row["oracle_exact"]), cid, mode, seed, branch, window)
                require(int(out["b_copy_menu_met"]) == max(rows[pick]["met"] for pick in order if pick[0] in COPY))
                counts["Independently scored split episode rows"] += 1

def verify_split_aggregates(summary_path, episodes, counts):
    dimensions = ("scope", "group", "window_ms", "menu", "branch")
    levels = ("t", "hindsight_t", "s", "e", "b", "o_copy", "copy_upper", "o_extended",
              "extended_upper", "b_copy_menu")
    gap_sources = {
        "s_minus_t": ("s", "t"),
        "hindsight_t_minus_t": ("hindsight_t", "t"),
        "s_minus_hindsight_t": ("s", "hindsight_t"),
        "e_minus_s": ("e", "s"),
        "b_minus_e": ("b", "e"),
        "o_minus_b": ("o_copy", "b"),
        "extended_minus_b": ("o_extended", "b"),
        "copy_hold_commit": ("o_copy", "b_copy_menu"),
        "copy_upper_minus_o": ("copy_upper", "o_copy"),
        "extended_upper_minus_o": ("extended_upper", "o_extended"),
    }
    groups = defaultdict(list)
    for r in episodes:
        keys = [("cell", r["cell"]), ("panel", r["partition"])]
        if r["region"] == "extended_sensitivity":
            keys.append(("panel", "carmap_sensitivity"))
        for scope, group in keys:
            for view in (r["branch"], "weighted"):
                w = 1 if view == r["branch"] else Fraction(r["weight"])
                groups[scope, group, r["window_ms"], r["menu"], view].append((w, r))
    recorded = mapping(read_csv(summary_path), lambda r: tuple(r[d] for d in dimensions))
    require(recorded.keys() == groups.keys())
    for key, observations in groups.items():
        row = recorded[key]
        results = {stage: sum(w * int(ep[f"{stage}_met"]) for w, ep in observations) for stage in levels}
        handovers = sum(w for w, _ in observations)
        require(handovers == int(row["handovers"]), key)
        require(Fraction(row["offered"]) == sum(w * int(ep["offered"]) for w, ep in observations), key)
        for oracle in ("copy", "extended"):
            require(int(row[f"{oracle}_n_inexact_branches"]) ==
                    sum(ep[f"{oracle}_exact"] == "False" for _, ep in observations), key, oracle)
        for stage, met in results.items():
            require(Fraction(row[f"{stage}_met"]) == met, key, stage)
            require(abs(Fraction(row[f"{stage}_frames_per_ho"]) - met / handovers) <= Fraction(1, 10**9), key, stage)
        for field, (high, low) in gap_sources.items():
            gap = results[high] - results[low]
            require(Fraction(row[f"{field}_frames"]) == gap, key, field)
            require(abs(Fraction(row[f"{field}_frames_per_ho"]) - gap / handovers) <= Fraction(1, 10**9), key, field)
        counts["Independently scored split decomposition rows"] += 1
        if key[0] == "panel" and key[3:] == ("runner", "weighted"):
            print(f"H_SPLIT {key[1]} W{key[2]} HO={handovers}" +
                  " " + " ".join(f"{k}={float(results[k] / handovers):.6f}" for k in
                    ("t", "s", "e", "b", "o_copy", "o_extended", "extended_upper")))

def key_summary(row):
    return row["cell"], int(row["window_ms"]), row["branch"], row["arm"]

def mapping(rows, key):
    data = {}
    for row in rows:
        unique(data, key(row), row)
    return data

def replay_folder(folder):
    if (folder / "replay" / "grid.csv").is_file():
        return folder / "replay"
    if (folder / "data" / "grid.csv").is_file():
        return folder / "data"
    if (folder / "grid.csv").is_file():
        return folder
    raise FileNotFoundError(folder)

def audit(folder, *, baseline=None, split_folder=None):
    replay = replay_folder(folder)
    baseline_replay = replay_folder(baseline) if baseline is not None else None
    if split_folder is None:
        candidates = (folder / "h_split", folder / "verification" / "results" / "h_split")
        split_folder = next((p for p in candidates if (p / "episodes.csv").is_file()), candidates[0])
    summary = mapping(sum([read_csv(replay / f"summary_{group}.csv") for group in ("main", "sensitivity")], []), key_summary)
    headroom = mapping(sum([read_csv(replay / f"headroom_{group}.csv") for group in ("main", "sensitivity")], []), key_summary)
    blocking = mapping(read_csv(replay / "episode_blocking.csv"),
                       lambda r: (r["cell"], int(r["seed"]), r["branch"], int(r["window_ms"]), r["arm"]))
    episode_records = read_csv(split_folder / "episodes.csv")
    split = mapping(episode_records,
                    lambda r: (r["cell"], int(r["window_ms"]), r["menu"], int(r["seed"]), r["branch"]))
    counts = Counter()
    raw_paths = sorted((replay / "raw").glob("*.jsonl.gz"))
    require({p.name.removesuffix(".jsonl.gz") for p in raw_paths}
            == {r["cell"] for r in read_csv(replay / "grid.csv")}, folder)
    require(len(raw_paths) == 7, folder)
    for path in raw_paths:
        meta, catalog = new = read_raw(path)
        if baseline is not None:
            old = read_raw(baseline_replay / "raw" / path.name)
            verify_new_vs_old(old, new, counts)
        validate_cell(meta, catalog, summary, headroom, blocking, split, counts, modern=baseline is not None)
        counts["Cells"] += 1
    require(not any((summary, headroom, blocking, split)), folder)
    verify_split_aggregates(split_folder / "decomposition.csv", episode_records, counts)
    print(json.dumps(counts, indent=2, sort_keys=True))

if __name__ == "__main__":
    audit(Path(sys.argv[1]), baseline=Path(sys.argv[2]) if len(sys.argv) > 2 else None,
          split_folder=Path(sys.argv[3]) if len(sys.argv) > 3 else None)

"""Prepare inputs, fit the policy grids, replay, and report paired outcomes."""
import argparse
import csv
import itertools
import json
import time
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from model import SLOT_MS, replay, video_frames
from nr import snr_to_mcs
from oracle import upper_bound

ROOT = Path(__file__).resolve().parents[1]
DATA = Path("/home/vantai/papers/r2/ranmec/datasets/r2_channel")
SMEC = DATA.parents[1] / "smec_full"
CONFIG = json.loads((ROOT / "config.json").read_text())
POLICIES = tuple(CONFIG["grid"])
HISTORY = round(CONFIG["channel_history_ms"] / SLOT_MS)
FULL_HISTORY = round(CONFIG["full_channel_history_ms"] / SLOT_MS)
FRAME_SLOTS = round((CONFIG["window_ms"] + CONFIG["drain_ms"]) / SLOT_MS)


def inputs():
    """Keep all per-file samples after the first recorded frame (warmup)."""
    params = {}
    inputs_path = SMEC / "measurements"
    for app in CONFIG["apps"]:
        base = inputs_path / "e2e-results-compute-contention" / app.lower() / "Dallas"
        dl_files = list((inputs_path / "latency-decomposition/Dallas/dl").glob(
            f"udp_latency_bytes{CONFIG['dl_bytes'][app]}_*.txt"
        ))
        dl = read_values(dl_files, 4, warmup=False)
        for level, subdir in CONFIG["source_compute"][app].items():
            files = sorted((base / subdir).glob("process_*.txt"))
            proc = read_values(files, 1 if app == "AR" else 3, warmup=True)
            params[app, level] = (proc, dl)
    return params


def read_values(paths, column, warmup):
    if not paths:
        raise ValueError("SMEC input files missing")
    values = []
    for path in paths:
        for line in path.read_text().splitlines():
            items = line.split()
            if not items or not items[0].isdigit() or (warmup and int(items[0]) <= 1):
                continue
            value = float(items[column])
            if value < 0 or not np.isfinite(value):
                raise ValueError(f"Invalid duration in {path}")
            values.append(value)
    if not values:
        raise ValueError(f"No timing samples in {paths}")
    return np.asarray(values)


def traces(name, data_dir, offset_db=0, history=HISTORY):
    length = history + FRAME_SLOTS
    source = data_dir / f"{name}_ul.csv"
    grouped = defaultdict(list)
    with source.open(newline="") as stream:
        for row in csv.DictReader(stream):
            value = int(row["mcs"]) if "mcs" in row else snr_to_mcs(
                float(row["sinr_db"]) + offset_db
            )
            grouped[row["series"]].append((float(row["time_ms"]), value))
    segments = {False: [], True: []}
    for series, rows in sorted(grouped.items()):
        stamps, mcs = np.asarray(sorted(rows)).T
        if np.any(np.diff(stamps) > 100):
            raise ValueError(f"Gap above 100 ms: {name}/{series}")
        # Disjoint intervals with warm history inside each interval.
        for first in range(int(stamps[0] / SLOT_MS), int(stamps[-1] / SLOT_MS) - length + 1,
                           length):
            slots = np.arange(first, first + length) * SLOT_MS
            indices = np.searchsorted(stamps, slots, side="right") - 1
            if indices.min() < 0:
                continue
            window = mcs[indices].astype(np.int8)
            weak = bool(window[history:].mean() <= CONFIG["weak_mean_mcs_max"])
            segments[weak].append((f"{series}:{first*SLOT_MS:g}ms", window))
    return segments


def allocate(pool, counts, rng):
    """Take disjoint channel segments across all phases of one scenario."""
    for need, is_weak in zip(counts, (False, True)):
        if need > len(pool[is_weak]):
            raise ValueError(f"Need {need} {'weak' if is_weak else 'good'} segments, "
                             f"only {len(pool[is_weak])} available")
    chosen = []
    for need, is_weak in zip(counts, (False, True)):
        ixs = rng.choice(len(pool[is_weak]), size=need, replace=False)
        chosen.extend(pool[is_weak][ix] for ix in ixs)
        for ix in sorted(ixs, reverse=True):
            del pool[is_weak][ix]
    return chosen


def replay_bundle(name, scenario, seed, segments, proc, dl, rank, choices, do_oracle):
    length = len(segments[0][1])
    history = length - FRAME_SLOTS
    app, level, n, weak = scenario
    ids = [item[0] for item in segments]
    lc_mcs = np.stack([item[1] for item in segments])
    # Separate BE channel assumption, shared across all policy arms.
    channel = np.vstack([lc_mcs, np.full((CONFIG["be_ues"], length),
                                        CONFIG["be_mcs_assumption"], dtype=np.int8)])
    rng = np.random.default_rng(seed)
    frames = video_frames(app, n, CONFIG["window_ms"], proc, dl, rng)
    estimate = float(np.median(proc))
    start = time.process_time()
    results = {}
    for policy, parameters in choices.items():
        opts = parameters if isinstance(parameters, list) else [parameters]
        results[policy] = [replay(policy, frames, channel, history, n, estimate, layers=rank,
                                  **option) for option in opts]
    result = {"dataset": name, "app": app, "level": level, "lc_ues": n, "weak_ues": weak,
              "seed": seed, "trace_segments": ids, "rank": rank, "results": results}
    if do_oracle:
        for label, half in (("O", False), ("O_half", True)):
            oracle = upper_bound(frames, channel, history, layers=rank, half_size=half)
            result[label] = {"met": oracle.met, "frames": len(frames),
                             "method": oracle.method, "individual": oracle.individually_feasible}
        for policy, alternatives in results.items():
            label = "O_half" if policy == "P6" else "O"
            assert all(row["met"] <= result[label]["met"] for row in alternatives), (
                scenario, seed, policy, result[label]
            )
    result["cpu_s"] = time.process_time() - start
    return result


def run_bundle(stuff):
    return replay_bundle(*stuff)


def first_choice(tuning):
    choices = {}
    for policy, grid in CONFIG["grid"].items():
        scores = [sum(row["results"][policy][i]["met"] for row in tuning)
                  for i in range(len(grid))]
        winner = int(np.argmax(scores))
        choices[policy] = grid[winner]
    return choices


def summarize(path, target):
    grouped = defaultdict(list)
    for line in path.read_text().splitlines():
        row = json.loads(line)
        key = tuple(row[k] for k in ("dataset", "app", "level", "lc_ues", "weak_ues", "rank"))
        grouped[key].append(row)
    summary = []
    for key, rows in sorted(grouped.items()):
        entry = dict(zip(("dataset", "app", "level", "lc_ues", "weak_ues", "rank"), key))
        entry["seeds"] = len(rows)
        rng = np.random.default_rng(CONFIG["bootstrap_seed"])
        indices = rng.integers(len(rows), size=(CONFIG["bootstrap_trials"], len(rows)))
        labels = (*POLICIES, "O", "O_half")
        score = np.array([[row["results"][p][0]["met"] / row["results"][p][0]["frames"]
                           if p in POLICIES else row[p]["met"] / row[p]["frames"]
                           for p in labels] for row in rows])
        boot = score[indices].mean(axis=1)
        best_i = int(np.argmax(score.mean(axis=0)[:5]))
        entry["best_baseline"] = labels[best_i]
        entry["policies"] = {}
        for i, p in enumerate(labels):
            raw = [row["results"][p][0] if p in POLICIES else row[p] for row in rows]
            result = {"met": sum(row["met"] for row in raw),
                      "frames": sum(row["frames"] for row in raw),
                      "share_percent": 100 * float(score[:, i].mean()),
                      "gap_pp": 100 * float((score[:, i] - score[:, best_i]).mean())}
            if len(rows) >= CONFIG["seeds"]["full_count"]:
                sample_gap = 100 * (boot[:, i] - boot[:, :5].max(axis=1))
                result["ci95_pp"] = np.quantile(sample_gap, [0.025, 0.975]).tolist()
            if p in POLICIES:
                for field in ("lc_prbs", "be_prbs", "miss_prbs", "dropped", "downshifted",
                              "downshifted_met", "saved_bytes"):
                    result[field] = sum(row[field] for row in raw)
                result["per_ue"] = [[sum(row["per_ue"][ue][k] for row in raw)
                                     for k in (0, 1)] for ue in range(entry["lc_ues"])]
                jain = [row["jain"] for row in raw if row["jain"] is not None]
                result["jain_mean"] = sum(jain) / len(jain) if jain else None
                result["jain_defined_seeds"] = len(jain)
            entry["policies"][p] = result
        summary.append(entry)
    target.write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def verdict(summary):
    qualified = [row for row in summary if row["weak_ues"] / row["lc_ues"] >= 1 / 6]
    qualifying_names = set()
    oracle_headroom = set()
    for row in qualified:
        result = row["policies"]
        if any(result[p]["gap_pp"] >= CONFIG["target_gain_pp"]
               and result[p]["ci95_pp"][0] > CONFIG["keep_ci_lower_pp"]
               for p in ("P5", "P6")):
            qualifying_names.add(row["dataset"])
        if result["O"]["gap_pp"] >= CONFIG["target_gain_pp"]:
            oracle_headroom.add(row["dataset"])
    if qualifying_names == set(CONFIG["dataset_names"]):
        return "KEEP"
    if oracle_headroom:
        return "NEEDS-WORK"
    return "KILL"


def write_timing(params, path):
    rows = []
    for (app, level), (proc, dl) in sorted(params.items()):
        rows.append(dict(app=app, level=level, compute_n=len(proc),
                         compute_median_ms=float(np.median(proc)),
                         dl_n=len(dl), dl_median_ms=float(np.median(dl))))
    path.write_text(json.dumps(rows, indent=2) + "\n")


def preliminary(data_dir, output, params):
    output.mkdir(parents=True, exist_ok=True)
    write_timing(params, output / "timings.json")
    # Diagnostic only: 2 LC, one natural weak window if available. Separate
    # from the tuned full-run matrix. Each channel interval is used at most
    # once across the two pilot seeds within each app/condition.
    for offset, rank in itertools.product(CONFIG["mapping_offsets_db"], CONFIG["ul_rank"]):
        path = output / f"pilot_offset_{offset}_rank_{rank}.jsonl"
        with path.open("w") as stream:
            for name in CONFIG["dataset_names"]:
                for (app, level), (proc, dl) in sorted(params.items()):
                    pool = traces(name, data_dir, offset)
                    rng = np.random.default_rng(8110)
                    for seed in CONFIG["seeds"]["pilot"]:
                        weak = int(bool(pool[True]))
                        try:
                            picked = allocate(pool, (2 - weak, weak), rng)
                        except ValueError as exc:
                            print(f"{name} {app} {level} seed {seed}: {exc}", flush=True)
                            continue
                        chosen = {p: CONFIG["grid"][p][0] for p in POLICIES}
                        chosen["P4"] = CONFIG["diagnostic_session"]
                        row = replay_bundle(name, (app, level, 2, weak), seed, picked,
                                            proc, dl, rank, chosen, True)
                        stream.write(json.dumps(row) + "\n")
                        stream.flush()
        summarize(path, path.with_suffix(".summary.json"))


def planned_full(args, params):
    specs = []
    audit = {}
    tests = CONFIG["seeds"]
    full_seeds = range(tests["full_first"], tests["full_first"] + tests["full_count"])
    for name in CONFIG["dataset_names"]:
        source = traces(name, args.data_dir, history=FULL_HISTORY)
        # Reserve a dataset-wide tuning split. A segment used to tune any
        # scenario never enters an evaluation scenario in that dataset.
        tune_budget = {
            False: max(CONFIG["lc_ues"]) * len(tests["tune"]),
            True: max(max(counts) for counts in CONFIG["weak_ues"].values()) * len(tests["tune"]),
        }
        tune_pool, full_pool = {}, {}
        for flag, available in source.items():
            shuffle = np.random.default_rng(8129 + int(flag)).permutation(len(available))
            ordered = [available[i] for i in shuffle]
            tune_pool[flag] = ordered[:tune_budget[flag]]
            full_pool[flag] = ordered[tune_budget[flag]:]
        audit[name] = {
            "total": {str(key): len(entries) for key, entries in source.items()},
            "tune": {str(key): len(entries) for key, entries in tune_pool.items()},
            "eval": {str(key): len(entries) for key, entries in full_pool.items()},
        }
        for app, level in sorted(params):
            for n in CONFIG["lc_ues"]:
                for weak in CONFIG["weak_ues"][str(n)]:
                    scenario = (app, level, n, weak)
                    groups = ((tests["tune"], tune_pool), (full_seeds, full_pool))
                    available = all(
                        len(pool[flag]) >= len(seeds) * need
                        for seeds, pool in groups
                        for need, flag in ((n - weak, False), (weak, True))
                    )
                    if not available:
                        audit[name][str(scenario)] = dict(
                            required_tune_good=len(tests["tune"]) * (n - weak),
                            required_tune_weak=len(tests["tune"]) * weak,
                            required_eval_good=len(full_seeds) * (n - weak),
                            required_eval_weak=len(full_seeds) * weak,
                        )
                        continue
                    rng = np.random.default_rng(8130)
                    picked = []
                    for seeds, phase_pool in groups:
                        pool = {key: entries.copy() for key, entries in phase_pool.items()}
                        picked.extend(allocate(pool, (n - weak, weak), rng) for _ in seeds)
                    specs.append((name, scenario, [*tests["tune"], *full_seeds], picked))
    print(json.dumps(audit, indent=2))
    expected = len(CONFIG["dataset_names"]) * len(params) * sum(
        len(counts) for counts in CONFIG["weak_ues"].values()
    )
    if len(specs) != expected:
        raise ValueError(f"Full test input coverage {len(specs)}/{expected} scenarios")
    if args.mode == "preflight":
        return
    with ProcessPoolExecutor(max_workers=args.workers) as pool, (
        args.output / "tuning.jsonl"
    ).open("w") as tune_stream, (args.output / "full.jsonl").open("w") as full_stream:
        for name, scenario, seeds, segments in specs:
            proc, dl = params[scenario[:2]]
            n_tune = len(tests["tune"])
            tune_args = [(name, scenario, seed, picks, proc, dl, 1, CONFIG["grid"], False)
                         for seed, picks in zip(seeds[:n_tune], segments[:n_tune])]
            tuned = list(pool.map(run_bundle, tune_args))
            for row in tuned:
                tune_stream.write(json.dumps(row) + "\n")
            tune_stream.flush()
            choices = first_choice(tuned)
            eval_args = [(name, scenario, seed, picks, proc, dl, 1, choices, True)
                         for seed, picks in zip(seeds[n_tune:], segments[n_tune:])]
            for row in pool.map(run_bundle, eval_args):
                row["policy_options"] = choices
                full_stream.write(json.dumps(row) + "\n")
                full_stream.flush()
    summary = summarize(args.output / "full.jsonl", args.output / "full.summary.json")
    print("VERDICT", verdict(summary))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("pilot", "preflight", "full"))
    parser.add_argument("--data-dir", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    params = inputs()
    if args.mode == "pilot":
        preliminary(args.data_dir, args.output, params)
    else:
        args.output.mkdir(parents=True, exist_ok=True)
        planned_full(args, params)


if __name__ == "__main__":
    main()

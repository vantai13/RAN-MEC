"""Train, replay and summarize the L_LADDER slot experiment."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import csv
from dataclasses import asdict
import gzip
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from statistics import mean
from time import perf_counter, process_time

from p3m.coupling import Evaluation
from p3m.ladder import (
    COPY_BASED_ARMS, GRIDS, HINT_ACCURACY, HINT_LEADS_MS, PILOT_SEEDS, PROFILES, PUBLISHED,
    TEST_SEEDS, TRAIN_SEEDS, arm_plan, cell_for, choose_oracle, remote_frame_bytes, resync_plan,
)
from p3m.mobility import COHORT_W, SLOT_MS

OPTIONS = tuple((arm, knobs) for arm, grid in GRIDS.items() for knobs in grid)
SIMPLICITY = {key: index for index, key in enumerate(OPTIONS)}
MAIN_OPTIONS = tuple(key for key in OPTIONS if key[0] != "L5-coord")
INPUT_SCALES = (.5, 2.)


def design():
    main = (
        cell_for(profile, env, speed, fps, budget, cross)
        for profile, env, speed, fps, budget, cross in product(
            PROFILES, ("uma", "umi"), (3, 30, 60), (60, 90), (10, 15, 20), (2, 5, 10))
    )
    fast = (cell_for(p, "uma", 60, 90, 20, 10, bw=10, panel="link10") for p in PROFILES)
    costly = (cell_for(p, "uma", 60, 90, 20, 20, panel="old_path20") for p in PROFILES)
    hint = (
        cell_for("carmap54", "uma", 60, 90, 20, 10, lead=lead, trace_class=group,
                 panel="hint_sweep")
        for lead, group in product(HINT_LEADS_MS, HINT_ACCURACY)
        if (lead, group) != (100, "driving")
    )
    heavy = cell_for("carmap54", "uma", 60, 90, 20, 20, rivals=4, interruption=50,
                     panel="radio_stress")
    return (*main, *fast, *costly, *hint, heavy)


def cell_id(cell):
    return (f"{cell.panel}_{cell.profile}_{cell.env}_v{cell.speed}_f{cell.fps}_"
            f"d{cell.budget}_x{cell.cross}_b{cell.bw}_h{cell.lead}_{cell.trace_class}")


PILOT_CELLS = (
    cell_for("carmap23", "umi", 30, 60, 15, 5),
    cell_for("carmap43", "umi", 3, 90, 10, 2),
    cell_for("carmap54", "uma", 60, 90, 20, 10),
    cell_for("emp046", "uma", 30, 60, 10, 5),
    cell_for("sim100", "uma", 3, 90, 15, 10),
    cell_for("carmap54", "uma", 60, 90, 20, 10, bw=10, panel="link10"),
    cell_for("carmap54", "uma", 60, 90, 20, 20, rivals=4, interruption=50,
             panel="radio_stress"),
)


def points(row):
    return 100 * (row["rival_reference_met"] - row["rival_met"]) / row["rival_offered"]


def metrics(evaluation, plan, window, baseline):
    ep = evaluation.ep
    outcome = evaluation.score(plan)[window]
    if outcome.rival_offered != baseline.rival_offered:
        raise AssertionError("Rival frame cohort changed between arms")
    fifo_bytes = evaluation.forwarded_fifo[evaluation.score_key(plan)][window]
    path_bytes = remote_frame_bytes(ep, plan, window)
    early = plan.early_freeze
    freeze = 0 if early is None else (early[1] - early[0]) * SLOT_MS
    return {
        **asdict(outcome),
        "rival_reference_met": baseline.rival_met,
        "blocking_ms": None if plan.copy_start == ep.stop else
                        max(0, plan.end_break - plan.ho) * SLOT_MS,
        "service_freeze_ms": (plan.end_break - plan.commit) * SLOT_MS,
        "early_freeze_ms": freeze,
        "state_mb": plan.copied_mb,
        "wrong_mb": plan.wrong_mb,
        "path_bytes": path_bytes,
        "fifo_bytes": fifo_bytes,
        "inter_edge_mb": plan.copied_mb + (path_bytes + fifo_bytes) / 1_000_000,
        "rlf": plan.rlf,
    }


def label(key):
    return f"{key[0]}:{'/'.join(map(str, key[1]))}"


def rank(candidates, values, window):
    """Higher W200 stop-time successes, fewer rival losses, grid simplicity."""
    def ordered(key):
        rows = [episode[key][window] for episode in values]
        return (sum(row["met"] for row in rows),
                sum(row["rival_met"] for row in rows), -SIMPLICITY[key])

    return max(candidates, key=ordered)


def replay(cell, seed, split, output, tuned=None):
    wall, cpu = perf_counter(), process_time()
    evaluation = Evaluation(cell, seed, "slot")
    ep = evaluation.ep
    plans = {key: arm_plan(ep, *key) for key in OPTIONS if key[0] in COPY_BASED_ARMS}
    # The paired L1 anchor can vary by cell after tuning. During train the same
    # canonical L1 is an additive constant for every candidate on a seed.
    reference = plans[("L1", GRIDS["L1"][0]) if tuned is None else tuned["L1"]]
    baseline = evaluation.score(reference)
    def score(plan):
        return tuple(metrics(evaluation, plan, w, baseline[w]) for w in range(len(COHORT_W)))

    values = {key: score(plan) for key, plan in plans.items()}
    timing = {}
    for arm in ("L5", "L5-coord"):
        keys = [(arm, knobs) for knobs in GRIDS[arm]]
        if tuned is not None:
            keys.remove(tuned[arm])
            keys.insert(0, tuned[arm])
        grid_cpu = process_time()
        for key in keys:
            start_cpu, evaluations = process_time(), evaluation.eval_count
            plans[key] = arm_plan(ep, *key)
            values[key] = score(plans[key])
            if tuned is not None and key == tuned[arm]:
                timing[f"{arm}_tuned_cpu_s"] = process_time() - start_cpu
                timing[f"{arm}_tuned_slot_evaluations"] = evaluation.eval_count - evaluations
        timing[f"{arm}_grid_cpu_s"] = process_time() - grid_cpu

    oracle = copy_oracle = None
    if split != "train":
        copy_options = {key: plan for key, plan in plans.items() if key[0] in COPY_BASED_ARMS}
        copy_winners, _ = choose_oracle(evaluation, copy_options)
        winners, sanity = choose_oracle(evaluation, {key: plans[key] for key in MAIN_OPTIONS})
        oracle, copy_oracle = [
            tuple((label(key), metrics(evaluation, plan, w, baseline[w]))
                  for w, (key, plan, _) in enumerate(picks))
            for picks in (winners, copy_winners)
        ]
        for name, picks, rows in (("oracle", winners, oracle), ("copy_oracle", copy_winners, copy_oracle)):
            for w, (key, plan, _) in enumerate(picks):
                output.write(json.dumps(dict(kind=name, split=split, seed=seed, arm=name,
                                             choice=label(key), window_ms=COHORT_W[w],
                                             plan=asdict(plan), **rows[w][1])) + "\n")
        output.write(json.dumps(dict(kind="sanity", split=split, seed=seed, **sanity)) + "\n")
        # The proxy size changes in this sensitivity only. Freeze training choices.
        for scale in INPUT_SCALES:
            plan = resync_plan(ep, tuned["L5"][1], input_scale=scale)
            for w, row in enumerate(score(plan)):
                output.write(json.dumps(dict(kind="input_sensitivity", split=split, seed=seed, arm="L5",
                                             knobs=tuned["L5"][1], window_ms=COHORT_W[w],
                                             plan=asdict(plan), **row)) + "\n")
    for key, rows in values.items():
        for w, row in enumerate(rows):
            output.write(json.dumps(dict(kind="candidate", split=split, seed=seed,
                                         arm=key[0], knobs=key[1], window_ms=COHORT_W[w],
                                         plan=asdict(plans[key]), **row)) + "\n")
    # A portable signature of the realized radio arrays is saved for all plans.
    radio_hash = sha256()
    for array in (ep.delta, ep.slow, ep.mcs, ep.capacity, *ep.rival_mcs):
        radio_hash.update(array.tobytes())
    input_hash = sha256()
    for array in (ep.releases, ep.sizes, ep.deadlines, *ep.windows):
        input_hash.update(array.tobytes())
    output.write(json.dumps(dict(kind="episode", split=split, seed=seed,
                                 anchor=ep.anchor, reference_ho=ep.reference_ho,
                                 hint=ep.hint, hint_correct=ep.hint_correct,
                                 radio_sha256=radio_hash.hexdigest(), input_sha256=input_hash.hexdigest(),
                                 attainable=bool(ep.attainable),
                                 slot_evaluations=evaluation.eval_count,
                                 cpu_s=process_time()-cpu, wall_s=perf_counter()-wall, **timing)) + "\n")
    output.flush()
    return values, (oracle, copy_oracle)


def summarize(name, picks, rows, oracle_rows, cell, split, window):
    offered = sum(row["offered"] for row in rows)
    met = sum(row["met"] for row in rows)
    blocking = [row["blocking_ms"] for row in rows if row["blocking_ms"] is not None]
    return dict(cell=cell_id(cell), region=cell.region, panel=cell.panel, split=split,
                window_ms=window, arm=name, status="OK", choices=" ".join(dict.fromkeys(picks)),
                episodes=len(rows), offered=offered, met=met,
                met_per_handover=mean(row["met"] for row in rows),
                miss_share=(offered - met) / offered,
                blocking_ms=mean(blocking) if blocking else "",
                service_freeze_ms=mean(row["service_freeze_ms"] for row in rows),
                early_freeze_ms=mean(row["early_freeze_ms"] for row in rows),
                inter_edge_mb=mean(row["inter_edge_mb"] for row in rows),
                state_mb=mean(row["state_mb"] for row in rows),
                wrong_mb=mean(row["wrong_mb"] for row in rows),
                rival_reference_met=sum(row["rival_reference_met"] for row in rows),
                rival_met=sum(row["rival_met"] for row in rows),
                rival_offered=sum(row["rival_offered"] for row in rows),
                rival_loss_pp=mean(points(row) for row in rows),
                rlf_count=sum(row["rlf"] for row in rows),
                oracle_gap_frames=mean(o["met"] - row["met"] for o, row in zip(oracle_rows, rows, strict=True)))


def cell_run(cell, split, output_dir):
    cpu, wall = process_time(), perf_counter()
    held_out = PILOT_SEEDS if split == "pilot" else TEST_SEEDS
    destination = output_dir / "raw" / f"{cell_id(cell)}.jsonl.gz"
    temporary = destination.with_suffix(".partial.gz")
    with gzip.open(temporary, "wt", compresslevel=1) as output:
        output.write(json.dumps(dict(kind="cell", cell=cell_id(cell), region=cell.region,
                                     configuration=asdict(cell))) + "\n")
        train = [replay(cell, seed, "train", output)[0] for seed in TRAIN_SEEDS]
        tuned = tune(train)
        output.write(json.dumps(dict(kind="tuned", configurations=tuned)) + "\n")
        values, oracles = zip(*(replay(cell, seed, split, output, tuned)
                                for seed in held_out), strict=True)
    temporary.rename(destination)
    rows, headroom = score_cell(cell, split, tuned, values, oracles)
    return rows, headroom, dict(cell=cell_id(cell), panel=cell.panel, region=cell.region,
                                train=len(TRAIN_SEEDS), evaluated=len(held_out),
                                cpu_s=process_time()-cpu, wall_s=perf_counter()-wall)


def tune(train):
    return {arm: rank(((arm, knobs) for knobs in grid), train, COHORT_W.index(200))
            for arm, grid in GRIDS.items()}


def score_cell(cell, split, tuned, values, oracles):
    rows, headroom = [], []
    for w, window in enumerate(COHORT_W):
        oracle_picks, oracle_rows = zip(*(record[0][w] for record in oracles), strict=True)
        copy_picks, copy_rows = zip(*(record[1][w] for record in oracles), strict=True)

        def collect(name, picks):
            return summarize(name, [label(key) for key in picks],
                             [episode[key][w] for episode, key in zip(values, picks, strict=True)],
                             oracle_rows, cell, split, window)

        def constant(name, pick):
            return collect(name, [pick] * len(values))

        rows.extend(constant(arm, key) for arm, key in tuned.items())
        best = rank([tuned[arm] for arm in PUBLISHED], values, w)
        best_row = constant(f"best_published_on_{split}", best)
        static = constant("best_static_in_hindsight", rank(MAIN_OPTIONS, values, w))
        adaptive = collect("best_per_seed_in_hindsight",
                           [rank(MAIN_OPTIONS, (episode,), w) for episode in values])
        oracle = summarize("oracle", oracle_picks, oracle_rows, oracle_rows, cell, split, window)
        copy_oracle = summarize("copy_oracle", copy_picks, copy_rows, oracle_rows, cell, split, window)
        rows.extend((best_row, copy_oracle, oracle))
        headroom.extend((best_row, constant("REF", tuned["REF"]), static, adaptive, copy_oracle, oracle))
    return rows, headroom


def run(split, workers, output_dir, shard_index=0, shard_count=1):
    cells = PILOT_CELLS if split == "pilot" else design()
    cells = cells[shard_index::shard_count]
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "raw").mkdir()
    with (output_dir / "grid.csv").open("x", newline="") as manifest:
        writer = csv.DictWriter(manifest, fieldnames=("cell", "region", *asdict(cells[0])))
        writer.writeheader()
        writer.writerows(dict(cell=cell_id(cell), region=cell.region, **asdict(cell)) for cell in cells)

    wall = perf_counter()
    groups = defaultdict(list)
    with ProcessPoolExecutor(max_workers=workers) as executor:
        jobs = {executor.submit(cell_run, cell, split, output_dir): cell for cell in cells}
        for job in as_completed(jobs):
            try:
                rows, headroom, timing = job.result()
            except Exception as error:
                executor.terminate_workers()
                raise RuntimeError(f"Cell {cell_id(jobs[job])} failed") from error
            suffix = "main" if jobs[job].panel == "main" else "sensitivity"
            for filename, records in ((f"summary_{suffix}", rows),
                                      (f"headroom_{suffix}", headroom), ("timing", [timing])):
                with (output_dir / f"{filename}.csv").open("a", newline="") as handle:
                    writer = csv.DictWriter(handle, fieldnames=tuple(records[0]))
                    if not groups[filename]:
                        writer.writeheader()
                    writer.writerows(records)
                groups[filename].extend(record["cell"] for record in records)
            print(f"completed={len(groups['timing'])}/{len(cells)} {timing}", flush=True)
    print(f"RUN_EXIT cells={len(cells)} workers={workers} wall_s={perf_counter()-wall:.3f}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("pilot", "full"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    args = parser.parse_args()
    maximum = len(PILOT_CELLS) if args.mode == "pilot" else len(design())
    if args.workers <= 0 or not (0 <= args.shard_index < args.shard_count <= maximum):
        parser.error("Specify positive workers and 0 <= shard-index < shard-count <= cell count")
    run("pilot" if args.mode == "pilot" else "test", args.workers, args.output,
        args.shard_index, args.shard_count)


if __name__ == "__main__":
    main()

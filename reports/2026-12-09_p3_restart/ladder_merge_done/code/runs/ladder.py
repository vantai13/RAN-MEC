"""Train, replay and summarize the migration ladder slot experiment."""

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
from fractions import Fraction
from time import perf_counter, process_time

from p3m.coupling import Evaluation
from p3m.ladder import (
    BRANCHES, COPY_ORACLE, EXTENDED_ORACLE, GRIDS, HINT_LEADS_MS, L5_OPTIONS, MAIN_OPTIONS,
    OPTIONS, PILOT_SEEDS, PROFILES, PUBLISHED, REPLAY_OPTIONS, TEST_SEEDS, TRAIN_SEEDS,
    arm_plan, cell_for, remote_frame_bytes, resync_plan,
)
from p3m.ladder_oracle import choose_oracle, extend_oracle
from p3m.mobility import COHORT_W, SLOT_MS

SIMPLICITY = {key: index for index, key in enumerate(REPLAY_OPTIONS)}
ORACLE_KINDS = {COPY_ORACLE: "copy_based_oracle", EXTENDED_ORACLE: "extended_oracle"}
DECISION_PANELS = ("main_carmap", "sensitivity")
INPUT_SCALES = (.5, 2.)


def design(panel=None):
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
        for lead, group in product(HINT_LEADS_MS, ("misc", "train"))
    )
    heavy = cell_for("carmap54", "uma", 60, 90, 20, 20, rivals=4, interruption=50,
                     panel="radio_stress")
    cells = (*main, *fast, *costly, *hint, heavy)
    if panel is None:
        return cells
    if panel not in DECISION_PANELS:
        raise ValueError(panel)
    return tuple(cell for cell in cells if
                 (cell.region == "sourced_profiles") == (panel == "main_carmap"))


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
    return {
        **asdict(outcome),
        "rival_reference_met": baseline.rival_met,
        "blocking_ms": None if plan.copy_start == ep.stop else
                        max(0, plan.end_break - plan.ho) * SLOT_MS,
        "service_freeze_ms": (plan.end_break - plan.commit) * SLOT_MS,
        "early_freeze_ms": 0 if early is None else (early[1] - early[0]) * SLOT_MS,
        "state_mb": plan.copied_mb,
        "wrong_mb": plan.wrong_mb,
        "replay_input_mb": (0 if plan.resync is None else
                            plan.resync.replay_mb + plan.resync.wrong_replay_mb),
        "path_bytes": path_bytes,
        "fifo_bytes": fifo_bytes,
        "inter_edge_mb": plan.copied_mb + (path_bytes + fifo_bytes) / 1_000_000,
        "rlf": plan.rlf,
        "hint_slot": plan.hint_slot,
        "actual_hint_lead_ms": (plan.ho - plan.hint_slot) * SLOT_MS if plan.hint_slot is not None else None,
        "copy_duration_ms": None if plan.copy_start == ep.stop else (plan.end_break - plan.copy_start) * SLOT_MS,
        "rounds": plan.rounds,
        "residual_mb": plan.residual_mb,
        "target_met": plan.target_met,
    }


def label(key):
    return f"{key[0]}:{'/'.join(map(str, key[1]))}"


def rank(candidates, values, window, accuracy):
    """Rank by expected W200 protected and rival frame counts, then grid order."""
    weight = round(accuracy * 1000)

    def ordered(key):
        correct = [episode["correct"][key][window] for episode in values]
        wrong = [episode["wrong"][key][window] for episode in values]
        return (*(weight * sum(row[field] for row in correct)
                  + (1000 - weight) * sum(row[field] for row in wrong)
                  for field in ("met", "rival_met")), -SIMPLICITY[key])

    return max(candidates, key=ordered)


def write_record(output, kind, split, seed, **fields):
    output.write(json.dumps(dict(kind=kind, split=split, seed=seed, **fields)) + "\n")


def replay(cell, seed, split, output, tuned=None):
    wall, cpu = perf_counter(), process_time()
    evaluation = Evaluation(cell, seed, "slot")
    ep = evaluation.ep
    values, oracles = {}, {}
    reference_key = ("L1", GRIDS["L1"][0]) if tuned is None else tuned["L1"]
    for branch in BRANCHES:
        branch_start = process_time()
        evaluations_before = evaluation.eval_count
        correct = branch == "correct"
        plans = {key: arm_plan(ep, *key, correct) for key in OPTIONS}
        baseline = evaluation.score(plans[reference_key])

        def score(plan):
            return tuple(metrics(evaluation, plan, w, baseline[w]) for w in range(len(COHORT_W)))

        values[branch] = {key: score(plan) for key, plan in plans.items()}
        # Seal the copy result before scoring the new streams.
        if split != "train":
            copy_winners, sanity = choose_oracle(evaluation, plans)
            write_record(output, "sanity", split, seed, branch=branch, **sanity)

        for key in REPLAY_OPTIONS[len(OPTIONS):]:
            plans[key] = arm_plan(ep, *key, correct)
            values[branch][key] = score(plans[key])

        if split != "train":
            winners, certificate = extend_oracle(evaluation, copy_winners, sanity,
                                                 {key: plans[key] for key in L5_OPTIONS})
            oracles[branch] = {}
            for name, selected, proof in ((COPY_ORACLE, copy_winners, sanity),
                                          (EXTENDED_ORACLE, winners, certificate)):
                oracles[branch][name] = []
                for w, (key, plan, _) in enumerate(selected):
                    row = dict(metrics(evaluation, plan, w, baseline[w]),
                               oracle_upper_bound=proof["upper_bound"][w], oracle_exact=proof["exact"][w])
                    if any(values[branch][k][w]["met"] > row["met"]
                           for k in (OPTIONS if name == COPY_ORACLE else MAIN_OPTIONS)):
                        raise AssertionError(("Oracle lost to an arm", seed, branch, COHORT_W[w], name))
                    oracles[branch][name].append((label(key), row))
                    write_record(output, ORACLE_KINDS[name], split, seed, branch=branch,
                                 arm=name, choice=label(key), window_ms=COHORT_W[w],
                                 plan=asdict(plan), **row)
            write_record(output, "extended_sanity", split, seed, branch=branch, **certificate)
            for scale in INPUT_SCALES:
                knobs = tuned["L5"][1]
                plan = resync_plan(ep, knobs, correct, input_scale=scale)
                for w, row in enumerate(score(plan)):
                    write_record(output, "input_sensitivity", split, seed, branch=branch,
                                 arm="L5", knobs=knobs, input_scale=scale, window_ms=COHORT_W[w],
                                 plan=asdict(plan), **row)
        for key, rows in values[branch].items():
            for w, row in enumerate(rows):
                write_record(output, "candidate", split, seed, branch=branch,
                             arm=key[0], knobs=key[1], window_ms=COHORT_W[w],
                             plan=asdict(plans[key]), **row)
        write_record(output, "branch", split, seed, branch=branch, weight=(
            cell.accuracy if branch == "correct" else float(1 - Fraction(str(cell.accuracy)))),
            slot_evaluations=evaluation.eval_count - evaluations_before, cpu_s=process_time()-branch_start)
    radio_hash = sha256()
    for array in (ep.delta, ep.slow, ep.mcs, ep.capacity, *ep.rival_mcs):
        radio_hash.update(array.tobytes())
    input_hash = sha256()
    for array in (ep.releases, ep.sizes, ep.deadlines, *ep.windows):
        input_hash.update(array.tobytes())
    write_record(output, "episode", split, seed, anchor=ep.anchor, reference_ho=ep.reference_ho,
                 radio_sha256=radio_hash.hexdigest(), input_sha256=input_hash.hexdigest(),
                 attainable=bool(ep.attainable),
                 slot_evaluations=evaluation.eval_count, cpu_s=process_time()-cpu, wall_s=perf_counter()-wall)
    output.flush()
    return values, oracles


def summarize(name, picks, rows, copy_rows, extended_rows, weights, cell, split, window, branch):
    def avg(field):
        return sum(weight * row[field] for weight, row in zip(weights, rows, strict=True))

    episodes = len(rows) // (2 if branch == "weighted" else 1)
    offered = avg("offered")
    met = avg("met")
    blocking = [(weight, row["blocking_ms"]) for weight, row in zip(weights, rows, strict=True)
                if row["blocking_ms"] is not None]
    migrating = sum(weight for weight, _ in blocking)
    oracle_met = sum(weight * row["met"] for weight, row in zip(weights, copy_rows, strict=True))
    upper = sum(weight * row["oracle_upper_bound"] for weight, row in zip(weights, copy_rows, strict=True))
    extended_met = sum(weight * row["met"] for weight, row in zip(weights, extended_rows, strict=True))
    extended_upper = sum(weight * row["oracle_upper_bound"]
                         for weight, row in zip(weights, extended_rows, strict=True))
    return dict(cell=cell_id(cell), region=cell.region, panel=cell.panel, split=split,
                window_ms=window, branch=branch, arm=name, status="OK",
                choices=" ".join(dict.fromkeys(picks)), episodes=episodes, offered=offered, met=met,
                met_per_handover=met / episodes, miss_share=(offered - met) / offered,
                migrating_handovers=migrating,
                blocking_ms=sum(weight * ms for weight, ms in blocking) / migrating if migrating else "",
                service_freeze_ms=avg("service_freeze_ms") / episodes,
                early_freeze_ms=avg("early_freeze_ms") / episodes,
                inter_edge_mb=avg("inter_edge_mb") / episodes, state_mb=avg("state_mb") / episodes,
                wrong_mb=avg("wrong_mb") / episodes, replay_input_mb=avg("replay_input_mb") / episodes,
                rival_reference_met=avg("rival_reference_met"), rival_met=avg("rival_met"),
                rival_offered=avg("rival_offered"),
                rival_loss_pp=sum(weight * points(row) for weight, row in zip(weights, rows, strict=True)) / episodes,
                rlf_count=avg("rlf"), menu_oracle_met=oracle_met, oracle_upper_bound=upper,
                oracle_exact=all(row["oracle_exact"] for row in copy_rows),
                oracle_gap_frames=(oracle_met - met) / episodes,
                upper_gap_frames=(upper - met) / episodes,
                extended_oracle_met=extended_met, extended_oracle_upper_bound=extended_upper,
                extended_oracle_exact=all(row["oracle_exact"] for row in extended_rows),
                extended_gap_frames=(extended_met - met) / episodes,
                extended_upper_gap_frames=(extended_upper - met) / episodes)


def cell_run(cell, split, output_dir):
    cpu, wall = process_time(), perf_counter()
    held_out = PILOT_SEEDS if split == "pilot" else TEST_SEEDS
    destination = output_dir / "raw" / f"{cell_id(cell)}.jsonl.gz"
    temporary = destination.with_suffix(".partial.gz")
    with gzip.open(temporary, "wt", compresslevel=1) as output:
        output.write(json.dumps(dict(kind="cell", cell=cell_id(cell), region=cell.region,
                                     configuration=asdict(cell))) + "\n")
        train = [replay(cell, seed, "train", output)[0] for seed in TRAIN_SEEDS]
        tuned = tune(train, cell.accuracy)
        output.write(json.dumps(dict(kind="tuned", configurations=tuned)) + "\n")
        values, oracles = zip(*(replay(cell, seed, split, output, tuned)
                                for seed in held_out), strict=True)
    temporary.rename(destination)
    rows, headroom, blocking = score_cell(cell, split, tuned, values, oracles)
    return rows, headroom, blocking, dict(cell=cell_id(cell), panel=cell.panel, region=cell.region,
                                          train=len(TRAIN_SEEDS), evaluated=len(held_out),
                                          cpu_s=process_time()-cpu, wall_s=perf_counter()-wall)


def tune(train, accuracy):
    w = COHORT_W.index(200)
    selected = {arm: rank(((arm, knobs) for knobs in grid), train, w, accuracy)
                for arm, grid in GRIDS.items()}
    for name, timer in (("REF-A3", False), ("REF-timer", True)):
        candidates = (("REF", knobs) for knobs in GRIDS["REF"] if (knobs[-1] == "anchor_timer") == timer)
        selected[name] = rank(candidates, train, w, accuracy)
    return selected


def score_cell(cell, split, tuned, values, oracles):
    rows, headroom, blocking = [], [], []
    accuracy = cell.accuracy
    branch_weights = dict(zip(BRANCHES, (accuracy, float(1 - Fraction(str(accuracy)))), strict=True))
    seeds = PILOT_SEEDS if split == "pilot" else TEST_SEEDS
    for w, window in enumerate(COHORT_W):
        best = rank([tuned[arm] for arm in PUBLISHED], values, w, accuracy)
        static = rank(MAIN_OPTIONS, values, w, accuracy)
        adaptive = [rank(MAIN_OPTIONS, (episode,), w, accuracy) for episode in values]
        best_name = f"best_published_on_{split}"
        stage1 = rank([tuned[arm] for arm in PUBLISHED[:3]], values, w, accuracy)
        stage2 = rank([tuned[arm] for arm in PUBLISHED[:4]], values, w, accuracy)
        stage3 = rank([tuned[arm] for arm in PUBLISHED[:5]], values, w, accuracy)
        choices = dict(tuned, **{"best_stage1": stage1, "best_stage2": stage2,
                                "best_stage3": stage3,
                                "L1-ew@L4-radio": ("L1-ew", tuned["L4"][1]),
                                "L1@L4-radio": ("L1", tuned["L4"][1]), best_name: best})
        arms = {name: [pick] * len(values) for name, pick in choices.items()}
        headroom_arms = dict(arms, best_static_in_hindsight=[static] * len(values),
                             best_per_seed_in_hindsight=adaptive)

        def collect(name, picks, branches):
            stored = [(branch, i, oracles[i][branch])
                      for i in range(len(values)) for branch in branches]
            selected = ([values[i][branch][picks[i]][w] for branch, i, _ in stored]
                        if picks is not None else [oracle[name][w][1] for _, _, oracle in stored])
            labels = [label(picks[i]) if picks is not None else oracle[name][w][0]
                      for _, i, oracle in stored]
            weights = [branch_weights[branch] if len(branches) > 1 else 1 for branch, _, _ in stored]
            return summarize(name, labels, selected, [o[COPY_ORACLE][w][1] for _, _, o in stored],
                             [o[EXTENDED_ORACLE][w][1] for _, _, o in stored],
                             weights, cell, split, window, "weighted" if len(branches) > 1 else branches[0])

        for branches in (BRANCHES, *[(branch,) for branch in BRANCHES]):
            rows.extend(collect(name, picks, branches) for name, picks in arms.items())
            ceilings = [collect(name, None, branches) for name in ORACLE_KINDS]
            rows.extend(ceilings)
            headroom.extend((collect(best_name, arms[best_name], branches),
                             collect("REF", arms["REF"], branches),
                             collect("best_static_in_hindsight", headroom_arms["best_static_in_hindsight"], branches),
                             collect("best_per_seed_in_hindsight", adaptive, branches), *ceilings))
        for seed, episode, oracle in zip(seeds, values, oracles, strict=True):
            for branch in BRANCHES:
                selected = {name: (label(pick), episode[branch][pick][w]) for name, pick in choices.items()}
                selected.update({name: oracle[branch][name][w] for name in ORACLE_KINDS})
                blocking.extend(dict(cell=cell_id(cell), region=cell.region, seed=seed,
                                     branch=branch, weight=branch_weights[branch], window_ms=window,
                                     arm=name, choice=pick, blocking_ms=row["blocking_ms"],
                                     service_freeze_ms=row["service_freeze_ms"],
                                     early_freeze_ms=row["early_freeze_ms"],
                                     inter_edge_mb=row["inter_edge_mb"], wrong_mb=row["wrong_mb"],
                                     actual_hint_lead_ms=row["actual_hint_lead_ms"],
                                     copy_duration_ms=row["copy_duration_ms"], rounds=row["rounds"],
                                     residual_mb=row["residual_mb"], target_met=row["target_met"])
                                for name, (pick, row) in selected.items())
    return rows, headroom, blocking


def run(split, workers, output_dir, shard_index=0, shard_count=1, panel=None):
    cells = PILOT_CELLS if split == "pilot" else design(panel)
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
                rows, headroom, blocking, timing = job.result()
            except Exception as error:
                for pending in jobs:
                    pending.cancel()
                raise RuntimeError(f"Cell {cell_id(jobs[job])} failed") from error
            suffix = "main" if jobs[job].region == "sourced_profiles" else "sensitivity"
            for filename, records in ((f"summary_{suffix}", rows),
                                      (f"headroom_{suffix}", headroom),
                                      ("episode_blocking", blocking), ("timing", [timing])):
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
    parser.add_argument("--panel", choices=DECISION_PANELS)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--shard-index", type=int, default=0)
    parser.add_argument("--shard-count", type=int, default=1)
    args = parser.parse_args()
    if (args.mode == "full") != (args.panel is not None):
        parser.error("--panel is required for full and omitted for pilot")
    maximum = len(PILOT_CELLS) if args.mode == "pilot" else len(design(args.panel))
    if not (1 <= args.workers <= 30 and 0 <= args.shard_index < args.shard_count <= maximum):
        parser.error("Specify 1 to 30 workers and 0 <= shard-index < shard-count <= panel cell count")
    run("pilot" if args.mode == "pilot" else "test", args.workers, args.output,
        args.shard_index, args.shard_count, args.panel)


if __name__ == "__main__":
    main()

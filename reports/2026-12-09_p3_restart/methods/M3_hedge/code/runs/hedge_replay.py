"""Replay the M3 menu through the original slot scorer on the second VM."""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
from fractions import Fraction
import gzip
import json
from math import isclose
from pathlib import Path
from time import perf_counter, process_time

from p3m.coupling import Evaluation
from p3m.hedge import hedged_plan
from p3m.ladder import GRIDS, L5_OPTIONS, OPTIONS, LadderCell, arm_plan
from p3m.ladder_oracle import choose_oracle, extend_oracle
from p3m.mobility import COHORT_W, SLOT_MS
from runs.hedge_score import (ARMS, BRANCHES, EXPLORE, PRESELECT, TRAIN, base_choices,
                              hedge_menu, name, rank)
from runs.ladder import cell_id, metrics, write_record

PUBLISHED_MENU = tuple((arm, knobs) for arm in ARMS for knobs in GRIDS[arm])
REFERENCE = ("L1", GRIDS["L1"][0])


def candidate(output, split, seed, branch, key, plan, outcomes):
    for w, row in zip(COHORT_W, outcomes, strict=True):
        write_record(output, "candidate", split, seed, branch=branch, arm=key[0],
                     knobs=key[1], window_ms=w, plan=asdict(plan), **row)


def audit_prefix(base, hedge):
    assert (base.ho, base.resume, base.rlf, base.target_out, base.target_back,
            base.hint_slot, base.early_freeze) == (
                hedge.ho, hedge.resume, hedge.rlf, hedge.target_out, hedge.target_back,
                hedge.hint_slot, hedge.early_freeze)
    assert base.wrong_mb == hedge.wrong_mb
    assert all(end <= hedge.ho for _, end, _ in hedge.input_transfers)
    assert base.input_transfers == hedge.input_transfers
    prefix = tuple(row for row in hedge.state_transfers if row[0] < hedge.ho)
    assert prefix == tuple(row for row in base.state_transfers if row[0] < base.ho)
    assert all(start + mb / rate / SLOT_MS <= hedge.ho + 1e-8 for start, mb, rate in prefix)
    assert isclose(sum(mb for _, mb, _ in prefix) +
                   sum(size for _, _, size in hedge.input_transfers) / 1_000_000,
                   hedge.wrong_mb, abs_tol=1e-9)
    assert isclose(sum(mb for _, mb, _ in hedge.state_transfers) +
                   sum(size for _, _, size in hedge.input_transfers) / 1_000_000,
                   hedge.copied_mb, abs_tol=1e-9)


def score_metrics(evaluation, reference, plan):
    out = tuple(metrics(evaluation, plan, i, baseline) for i, baseline in enumerate(reference))
    if "|hedge_L5_" in plan.reason:
        for row in out:
            row["state_mb"] = plan.copied_mb - row["replay_input_mb"]
    return out


def record_oracle(output, seed, branch, winners, certificate, evaluation, reference, hedges):
    scores = {key: evaluation.score(plan) for key, plan in hedges.items()}
    for i, (key, original, incumbent) in enumerate(winners):
        best = max(scores, key=lambda k: (scores[k][i].met, scores[k][i].rival_met))
        better = scores[best][i].met > incumbent
        upper = certificate["upper_bound"][i]
        for kind, pick, plan, bound in (
            ("extended_oracle", key, original, upper),
            ("union_oracle", best if better else key, hedges[best] if better else original,
             max(upper, scores[best][i].met)),
        ):
            row = metrics(evaluation, plan, i, reference[i]) if kind == "extended_oracle" else (
                score_metrics(evaluation, reference, plan)[i])
            assert row["met"] <= bound <= row["offered"]
            if kind == "union_oracle":
                assert all(result[i].met <= row["met"] for result in scores.values())
            write_record(output, kind, "explore", seed, branch=branch, window_ms=COHORT_W[i],
                         arm=kind, choice=name(pick), plan=asdict(plan), **row,
                         oracle_upper_bound=bound, oracle_exact=row["met"] == bound)


def replay(cell, seed, split, output, *, hmenu=(), oracle=False, only_hedges=False, reference_key=REFERENCE):
    cpu = process_time()
    evaluation = Evaluation(cell, seed, "slot")
    ep = evaluation.ep
    values = {}
    identity = audited = 0
    for branch in BRANCHES:
        correct = branch == "correct"
        required = dict.fromkeys(PUBLISHED_MENU) if not only_hedges else {}
        required.update(dict.fromkeys((key[0].split("-")[1], key[1]) for key in hmenu))
        required[reference_key] = None
        if oracle:
            required.update(dict.fromkeys(OPTIONS))
        plans = {key: arm_plan(ep, *key, correct) for key in required}
        reference = evaluation.score(plans[reference_key])
        scores = {}
        if not only_hedges:
            for key in PUBLISHED_MENU:
                plan = plans[key]
                rows = score_metrics(evaluation, reference, plan)
                candidate(output, split, seed, branch, key, plan, rows)
                scores[key] = rows

        hedges = {}
        for key in hmenu:
            _, arm, fallback = key[0].split("-")
            base_key = (arm, key[1])
            base = plans[base_key]
            plan = hedged_plan(ep, arm, key[1], fallback, correct, base=base)
            rows = score_metrics(evaluation, reference, plan)
            if correct or fallback == "cold" or base.hint_slot is None:
                base_rows = scores.get(base_key) or score_metrics(evaluation, reference, base)
                assert json.dumps((asdict(plan), rows)) == json.dumps((asdict(base), base_rows))
                identity += correct
            else:
                audit_prefix(base, plan)
                audited += 1
            candidate(output, split, seed, branch, key, plan, rows)
            hedges[key] = plan

        if oracle:
            copy_winners, copy_certificate = choose_oracle(evaluation, {key: plans[key] for key in OPTIONS})
            winners, certificate = extend_oracle(evaluation, copy_winners, copy_certificate,
                                                 {key: plans[key] for key in L5_OPTIONS})
            record_oracle(output, seed, branch, winners, certificate, evaluation, reference, hedges)
        for window, index in zip(COHORT_W, range(len(COHORT_W)), strict=True):
            values[seed, branch, window] = {key: rows[index] for key, rows in scores.items()}
    write_record(output, "m3_check", split, seed, hedge_only=only_hedges, correct_identity=identity,
                 wrong_prefix_audited=audited, slot_evaluations=evaluation.eval_count,
                 cpu_s=process_time() - cpu)
    return values


def run_cell(spec, output_dir, eval_seeds, train_seeds=TRAIN):
    cell = LadderCell(**spec["configuration"])
    if cell_id(cell) != spec["cell"] or cell.region != spec["region"]:
        raise ValueError("Invalid manifest cell")
    raw = output_dir / "raw" / (spec["cell"] + ".jsonl.gz")
    partial = raw.with_suffix(".partial.gz")
    wall, cpu = perf_counter(), process_time()
    with gzip.open(partial, "xt", compresslevel=3) as output:
        output.write(json.dumps({"kind": "cell", **spec, "schema": "m3-1"}) + "\n")
        training = {}
        for seed in train_seeds:
            training.update(replay(cell, seed, "train", output))
        fig9 = Fraction(str(cell.accuracy))
        deployed_bases = base_choices(training, PUBLISHED_MENU, train_seeds, fig9)
        cv_bases = base_choices(training, PUBLISHED_MENU, PRESELECT, fig9)
        hmenu = tuple(dict.fromkeys((*hedge_menu(deployed_bases), *hedge_menu(cv_bases))))
        assert len(hmenu) <= 24
        write_record(output, "m3_menu", "train", None, menu=[name(k) for k in hmenu],
                     deploy={arm: name(k) for arm, k in deployed_bases.items()},
                     cv={arm: name(k) for arm, k in cv_bases.items()})
        for seed in train_seeds:
            replay(cell, seed, "train", output, hmenu=hmenu, only_hedges=True)
        ref = rank([k for k in PUBLISHED_MENU if k[0] == "L1"], training, train_seeds, fig9)
        for seed in eval_seeds:
            replay(cell, seed, "explore", output, hmenu=hmenu, oracle=spec["oracle"], reference_key=ref)
        timing = dict(cpu_s=process_time()-cpu, wall_s=perf_counter()-wall)
        write_record(output, "m3_timing", "explore", None, **timing)
    partial.rename(raw)
    return dict(cell=spec["cell"], oracle=spec["oracle"], **timing)


def run_batch(cells, output, workers):
    if not cells:
        raise ValueError("Empty cell batch")
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(run_cell, cell, output, EXPLORE) for cell in cells]
        answers = []
        for future in as_completed(futures):
            row = future.result()
            print(json.dumps(row), flush=True)
            answers.append(row)
    return answers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=14)
    parser.add_argument("--phase", choices=("timing", "remaining"), required=True)
    args = parser.parse_args()
    cells = json.loads(args.manifest.read_text())
    if not 1 <= args.workers <= 14 or not 1 <= len(cells) <= 40:
        parser.error("M3 permits at most 14 workers and 40 cells")
    if (len({spec["cell"] for spec in cells}) != len(cells) or
        sum(spec["region"] == "sourced_profiles" for spec in cells) > 24 or
        sum(spec["region"] != "sourced_profiles" for spec in cells) > 16 or
        sum(spec["oracle"] for spec in cells) > 4 or not 1 <= sum(spec["timing"] for spec in cells) <= 4):
        parser.error("Invalid M3 design")
    raw = args.output / "raw"
    timing_file = args.output / "timing.json"
    timed = [spec for spec in cells if spec["timing"]]
    remaining = [spec for spec in cells if not spec["timing"]]
    if args.phase == "timing":
        raw.mkdir(parents=True, exist_ok=False)
        start = perf_counter()
        answers = run_batch(timed, args.output, args.workers)
        timing_wall = perf_counter() - start
        # Longest timed cell, waves rounded up, with 2x allowance for contention.
        waves = (len(remaining) + args.workers - 1) // args.workers
        projection = timing_wall + 2 * waves * max(row["wall_s"] for row in answers)
        result = dict(timing_wall_s=timing_wall, projected_total_wall_s=projection,
                      workers=args.workers, cells=answers)
        timing_file.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result), flush=True)
    else:
        result = json.loads(timing_file.read_text())
        if args.workers != result["workers"] or result["projected_total_wall_s"] >= 4 * 3600:
            raise ValueError("Timing did not fit the four-hour budget with this workforce")
        if any(not (raw / (spec["cell"] + ".jsonl.gz")).is_file() for spec in timed):
            raise ValueError("Timing phase is incomplete")
        selected = [spec for spec in remaining if not (raw / (spec["cell"] + ".jsonl.gz")).exists()]
        if selected:
            run_batch(selected, args.output, args.workers)


if __name__ == "__main__":
    main()

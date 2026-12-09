"""Run the premise check, followed by matched mobility/controller experiments."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, replace
from itertools import product
from hashlib import blake2b
import json
from pathlib import Path
from statistics import mean
from time import perf_counter, process_time

import numpy as np

from p3m.coupling import B2_TIMER_GRID, BASELINES, WEIGHTS, Evaluation, baseline
from p3m.mobility import COHORT_W, SLOT_MS, Cell
from p3m.readiness import MATCHED_PREP, METHODS, ORIGINAL, RIVAL_AWARE, controller

TRAIN = tuple(range(18000, 18010))
TEST = tuple(range(28000, 28010))
PARAMS = {
    "size": (2.3, 10, 50), "dynamic": (.041, .2), "bw": (1, 10),
    "overhead": (2, 5, 10), "cross": (2, 5, 10, 20), "speed": (3, 30, 60),
    "env": ("umi", "uma"), "fps": (60, 90), "budget": (10, 15, 20),
    "load": (.7, .9), "rivals": (1, 4), "lead": (50, 100, 200),
    "accuracy": (.85, .97), "interruption": (0, 20, 50),
}


def design(name):
    if name == "pilot":
        x = Cell()
        return [replace(x, size=50, bw=1, dynamic=.2, speed=60, cross=20, env="uma", fps=90,
                        budget=20, rivals=4, lead=50, overhead=10, interruption=50, accuracy=.85),
                replace(x, size=10, speed=3, env="uma", fps=90, cross=10, lead=50, budget=10,
                        load=.9, interruption=20)]
    if name == "full":
        return (Cell(**dict(zip(PARAMS, vals, strict=True))) for vals in product(*PARAMS.values()))
    core = ("size", "bw", "speed", "cross", "lead", "env")
    auxiliary = tuple(k for k in PARAMS if k not in core)
    cells = []
    for i, points in enumerate(product(*(PARAMS[k] for k in core))):
        for repeat in range(2):
            extra = {}
            for j, k in enumerate(auxiliary):
                values = PARAMS[k]
                key = blake2b(f"{i}/{j}".encode(), digest_size=4).digest()
                extra[k] = values[(int.from_bytes(key, "little") + repeat) % len(values)]
            cells.append(Cell(**(dict(zip(core, points, strict=True)) | extra)))
    if name == "radio":
        return [replace(Cell(), **dict(zip(("speed", "env", "interruption", "qout", "t310", "reestablish", "los", "burst"), vals)))
                for vals in product((3, 60), ("umi", "uma"), (0, 20, 50), (-9, -3), (50, 200),
                                    (50, 200), (False, True), (0, 2))]
    return cells


def cell_id(cell):
    return "_".join(map(str, asdict(cell).values()))


def load_cells(path):
    return [Cell(**json.loads(line)) for line in path.read_text().splitlines() if line]


def cell_run(args):
    cell, train_seeds, test_seeds, engine, oracle_step, max_extra, radio_reference, methods, frontier, b2_timer = args
    wall, cpu = perf_counter(), process_time()
    rows = []
    train = [Evaluation(cell, seed, engine) for seed in train_seeds]
    train_eligible = [item for item in train if item.ep.attainable]
    tuning = train_eligible or train
    if engine == "slot":
        # One scheduler across arms. Use M10 EDF-drop at the highest protected
        # control score subject to its weight-1 rival rate less one percentage point.
        weight_scores = {}
        for weight in WEIGHTS:
            for item in tuning:
                item.set_weight(weight)
            weight_scores[weight] = [item.score(item.ep.control())[1] for item in tuning]
        floor = sum(o.rival_met - .01*o.rival_offered for o in weight_scores[1])
        weight = max((w for w in WEIGHTS if sum(o.rival_met for o in weight_scores[w]) >= floor),
                     key=lambda w: (sum(o.met for o in weight_scores[w]), sum(o.rival_met for o in weight_scores[w]), -abs(w-1)))
        for item in train:
            item.set_weight(weight)
    else:
        weight = 1

    def record(seed_run, split, arm, knobs, plan, outcomes, chosen, strongest, control, frontier_tags=("", "")):
        ep = seed_run.ep
        options = "/".join(map(str, knobs))
        for w, observed, reference, chosen_opts, selected_arm in zip(
                COHORT_W, outcomes, control, chosen, strongest, strict=True):
            rows.append(dict(cell=cell_id(cell), region=cell.region, **asdict(cell),
                             seed=ep.seed, split=split, engine=engine, weight=weight, window_ms=w,
                             cohort_first=ep.start, cohort_stop_exclusive=ep.ends[COHORT_W.index(w)],
                             arm=arm, knobs=options, selected=int(chosen_opts), incumbent=selected_arm,
                             frontier_tag=frontier_tags[COHORT_W.index(w)],
                             tuned_method=tuned_method[COHORT_W.index(w)] if methods else "",
                             attainable=int(ep.attainable), zero_solo=int(ep.solo == 0),
                             solo_bytes_per_slot=ep.solo, xr_only_load=ep.xr_load,
                             interference_a=ep.activity[0], interference_b=ep.activity[1],
                             anchor=ep.anchor, hint=ep.hint, hint_correct=int(ep.hint_correct),
                             ref_ho=ep.reference_ho, ho=plan.ho, resume=plan.resume,
                             copy_start=plan.copy_start, commit=plan.commit, break_end=plan.end_break,
                             target_out=plan.target_out, target_back=plan.target_back,
                             rlf=plan.rlf, reason=plan.reason, copied_mb=plan.copied_mb,
                             usable_ms=(plan.safe_until-ep.anchor)*SLOT_MS if plan.safe_until is not None else None,
                             wrong_mb=plan.wrong_mb, met=observed.met, offered=observed.offered,
                             rival_met=observed.rival_met, rival_offered=observed.rival_offered,
                             be_bytes=observed.be_bytes, be_offered=observed.be_offered,
                             control_met=reference.met, control_rival_met=reference.rival_met,
                             control_be_bytes=reference.be_bytes, loss=reference.met-observed.met,
                             or_upper=seed_run.oracle_bounds[COHORT_W.index(w)][0] if arm == "OR" and chosen_opts else None,
                             or_exact=int(seed_run.oracle_bounds[COHORT_W.index(w)][1]) if arm == "OR" and chosen_opts else None))

    baseline_grids = BASELINES | {"B2": B2_TIMER_GRID} if b2_timer else BASELINES
    grids = baseline_grids | MATCHED_PREP | METHODS if methods else baseline_grids
    options = [(arm, knobs) for arm, grid in grids.items() for knobs in grid]

    def choose_plan(ep, arm, knobs):
        return (baseline(ep, arm, knobs, fixed_wait=b2_timer and arm == "B2")
                if arm in BASELINES else controller(ep, arm, knobs))
    attempted = []
    for item in train:
        ctrl = item.score(item.ep.control())
        data = {}
        for arm, knobs in options:
            plan = choose_plan(item.ep, arm, knobs)
            data[arm, knobs] = plan, item.score(plan)
        attempted.append((item, ctrl, data))
    used = [x for x in attempted if x[0].ep.attainable] or attempted

    def train_rank(arm, knobs, w):
        vals = [data[arm, knobs] for _, _, data in used]
        natural = sum(p.reason != "cap_fallback" for p, _ in vals)
        return (natural == len(vals), sum(value[w].met for _, value in vals), -sum(p.rlf for p, _ in vals),
                sum(value[w].rival_met for _, value in vals), sum(value[w].be_bytes for _, value in vals),
                -sum(p.copied_mb for p, _ in vals), -sum(p.ho for p, _ in vals))

    chosen = {arm: tuple(max(grid, key=lambda k: train_rank(arm, k, w)) for w in range(2))
              for arm, grid in grids.items() if arm not in RIVAL_AWARE}
    incumbent = tuple(max(BASELINES, key=lambda a: train_rank(a, chosen[a][w], w)) for w in range(2))
    tuned_method = tuple(max(ORIGINAL, key=lambda a: train_rank(a, chosen[a][w], w)) for w in range(2)) if methods else ()

    def rival_rank(arm, knobs, w):
        # R3A: on TRAIN, keep the rivals within 1 pp of the incumbent's train rival frames, then maximize
        # protected frames; if no option meets the floor, take the one with the most rival frames.
        ref = [data[incumbent[w], chosen[incumbent[w]][w]][1][w] for _, _, data in used]
        floor = sum(o.rival_met - .01*o.rival_offered for o in ref)
        base = train_rank(arm, knobs, w)
        ok = base[3] >= floor
        return (base[0], ok, base[1] if ok else base[3], *base[1:])

    for arm in RIVAL_AWARE:
        if arm in grids:
            chosen[arm] = tuple(max(grids[arm], key=lambda k: rival_rank(arm, k, w)) for w in range(2))
    chosen = {arm: chosen[arm] for arm in grids}
    for item, ctrl, data in attempted:
        record(item, "train", "NC", (), item.ep.control(), ctrl, (True, True), incumbent, ctrl)
        for (arm, knobs), (p, outcome) in data.items():
            selected = tuple(knobs == k for k in chosen[arm])
            record(item, "train", arm, knobs, p, outcome, selected, incumbent, ctrl)

    def frontier_options(arm, w):
        reference = train_rank(arm, chosen[arm][w], w)
        comparable = [(k, train_rank(arm, k, w)) for k in grids[arm]]
        close = [(k, r) for k, r in comparable if r[0] == reference[0] and r[1] >= reference[1]-len(used)]
        rival = max(close, key=lambda pair: (pair[1][3], pair[1][4], pair[1][1], pair[1][2], pair[1][5]))[0]
        copy = max(close, key=lambda pair: (pair[1][2], pair[1][5], pair[1][1], pair[1][3], pair[1][4]))[0]
        return chosen[arm][w], rival, copy

    operating = {arm: tuple(frontier_options(arm, w) if frontier else (selection[w],)
                            for w in range(len(COHORT_W))) for arm, selection in chosen.items()}
    max_slot_scoring = 0
    for seed in test_seeds:
        item = Evaluation(cell, seed, engine, weight)
        ctrl = item.score(item.ep.control())
        record(item, "test", "NC", (), item.ep.control(), ctrl, (True, True), incumbent, ctrl)
        baseline_plans = []
        selected_plans = {}
        for arm, selection in chosen.items():
            for knobs in dict.fromkeys(k for per_window in operating[arm] for k in per_window):
                plan = choose_plan(item.ep, arm, knobs)
                baseline_plans.append(plan)
                selected_plans[arm, knobs] = plan
                tags = tuple("|".join(name for name, k in zip(("protected", "rival", "copy"), ks) if k == knobs)
                             for ks in operating[arm])
                record(item, "test", arm, knobs, plan, item.score(plan), tuple(knobs == k for k in selection),
                       incumbent, ctrl, tags)
        if radio_reference:
            arm = incumbent[-1]
            plan = selected_plans[arm, chosen[arm][-1]]
            perfect = replace(plan, copy_start=plan.ho, commit=plan.ho, end_break=plan.ho,
                              copied_mb=0, wrong_mb=0, reason="incumbent_radio_ideal_edge")
            record(item, "test", "NC_RADIO", (), perfect, item.score(perfect), (True, True), incumbent, ctrl)
        picked = item.oracle(baseline_plans, oracle_step, max_extra)
        for plan in dict.fromkeys(p for p in picked if p is not None):
            record(item, "test", "OR", (), plan, item.score(plan), tuple(plan == p for p in picked), incumbent, ctrl)
        max_slot_scoring = max(max_slot_scoring, item.eval_count)
    return rows, dict(cell=cell_id(cell), wall=perf_counter()-wall, cpu=process_time()-cpu,
                      train_attainable=len(train_eligible), test_engine_scores_max=max_slot_scoring,
                      mean_train_control=mean(control[1].met for _, control, _ in attempted))


def write_rows(path, rows):
    if not rows:
        return
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("engine", choices=("upstream", "slot", "manifest"))
    cli.add_argument("out", type=Path)
    cli.add_argument("--design", choices=("pilot", "broad", "full", "radio"), default="broad")
    cli.add_argument("--manifest", type=Path)
    cli.add_argument("--workers", type=int, choices=(1, 2, 3), default=1)
    cli.add_argument("--pilot", action="store_true")
    cli.add_argument("--radio-reference", action="store_true", help="Secondary shared incumbent-radio control")
    cli.add_argument("--methods", action="store_true", help="Run the readiness variants after the premise check")
    cli.add_argument("--extra-test", action="store_true", help="Include exploration seeds 38000–38009")
    cli.add_argument("--test-base", type=int, help="R3A: replace the test seeds by test_base..test_base+9")
    cli.add_argument("--frontier", action="store_true", help="Test symmetric train-selected rival and copy options")
    cli.add_argument("--b2-timer", action="store_true", help="Replace B2 by the explicit static-wait sensitivity")
    cli.add_argument("--oracle-step", type=float, default=4)
    cli.add_argument("--oracle-max-extra", type=int, default=0, help="New slot scores per window and seed; 0 is exhaustive")
    cli.add_argument("--shard", type=int, default=0)
    cli.add_argument("--shards", type=int, default=1)
    args = cli.parse_args()
    cells = load_cells(args.manifest) if args.manifest else design(args.design)
    if args.engine == "manifest":
        with args.out.open("x") as stream:
            for i, cell in enumerate(cells):
                if i % args.shards == args.shard:
                    stream.write(json.dumps(asdict(cell)) + "\n")
        return
    args.out.mkdir(parents=True, exist_ok=False)
    cells = [cell for i, cell in enumerate(cells) if i % args.shards == args.shard]
    train, test = (TRAIN[:2], TEST[:2]) if args.pilot else (TRAIN, TEST)
    if args.extra_test:
        test = test + tuple(range(38000, 38010))
    if args.test_base is not None:
        assert not 68000 <= args.test_base < 69000 and args.test_base not in (18000, 28000, 38000)
        test = tuple(range(args.test_base, args.test_base + (2 if args.pilot else 10)))
    config = dict(vars(args), out=str(args.out), manifest=str(args.manifest), train=train, test=test,
                  cells=len(cells), outline="R2A premise, paired release clock")
    (args.out/"config.json").write_text(json.dumps(config, indent=2) + "\n")
    items = [(cell, train, test, args.engine, args.oracle_step, args.oracle_max_extra, args.radio_reference, args.methods, args.frontier, args.b2_timer) for cell in cells]
    with (args.out/"manifest.jsonl").open("w") as stream:
        for cell in cells:
            stream.write(json.dumps(asdict(cell)) + "\n")
    times = []

    def consume(results):
        with (args.out/"raw.csv").open("w", newline="") as stream:
            writer = None
            for i, (rows, elapsed) in enumerate(results):
                if writer is None:
                    writer = csv.DictWriter(stream, tuple(rows[0]))
                    writer.writeheader()
                writer.writerows(rows)
                stream.flush()
                times.append(elapsed)
                write_rows(args.out/"timing.csv", times)
                if i < 4 or (i+1) % 25 == 0 or i+1 == len(cells):
                    print(f"{i+1}/{len(cells)} {elapsed}", flush=True)

    if args.workers == 1:
        consume(map(cell_run, items))
    else:
        with ProcessPoolExecutor(args.workers) as workers:
            consume(workers.map(cell_run, items, chunksize=1))


if __name__ == "__main__":
    main()

"""Build the stratified M2 panel and replay it on the second VM."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
import gzip
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from time import perf_counter, process_time

from p3m.coupling import Evaluation
from p3m.frugal import M2_OPTIONS, arm_choice
from p3m.ladder import BRANCHES, COPY_ORACLE, EXTENDED_ORACLE, MAIN_OPTIONS, OPTIONS, TRAIN_SEEDS, arm_plan
from p3m.ladder_oracle import choose_oracle, extend_oracle
from p3m.mobility import COHORT_W
from runs.frugal_score import EXPLORE_SEEDS, write_csv
from runs.ladder import ORACLE_KINDS, PILOT_CELLS, cell_id, design, label, metrics, observations, write_record


FACTORS = ("profile", "env", "speed", "fps", "budget", "cross", "bw", "lead", "trace_class",
           "panel", "rivals", "interruption")
MAX_WORKERS = 14
ORACLE_CELLS = frozenset(cell_id(c) for c in PILOT_CELLS
                         if c.region == "sourced_profiles" or c.panel == "radio_stress")


def signatures(cell):
    terms = [(factor, getattr(cell, factor)) for factor in FACTORS]
    return set(terms), set(combinations(terms, 2))


def stratified(panel, count):
    """Use only declared cell factors and saved-pilot locations, without outcomes."""
    grid = design(panel)
    singles, pairs = zip(*(signatures(cell) for cell in grid), strict=True)
    frequency = Counter(level for cell_levels in singles for level in cell_levels)
    mandatory = set(frequency)
    pool = list(range(len(grid)))
    initial = [grid.index(cell) for cell in PILOT_CELLS if cell in grid]
    selected, covered_levels, covered_pairs = [], set(), set()
    for _ in range(count):
        if initial:
            choice = initial.pop(0)
        else:
            choice = max(pool, key=lambda i: (
                len(singles[i] - covered_levels),
                sum((1 / frequency[level] for level in sorted(singles[i] - covered_levels))),
                len(pairs[i] - covered_pairs), -i))
        selected.append(grid[choice])
        pool.remove(choice)
        covered_levels.update(singles[choice])
        covered_pairs.update(pairs[choice])
    if covered_levels != mandatory:
        raise AssertionError((panel, sorted(mandatory - covered_levels)))
    return selected, {"marginal_levels": len(covered_levels),
                      "pairwise_levels_covered": len(covered_pairs),
                      "pairwise_levels_possible": len(set.union(*pairs))}


def write_design(destination):
    destination.mkdir(parents=True, exist_ok=True)
    rows, coverage = [], {}
    for panel, count in (("main_carmap", 24), ("sensitivity", 16)):
        cells, coverage[panel] = stratified(panel, count)
        for c in cells:
            name = cell_id(c)
            rows.append(dict(cell=name, partition=panel, region=c.region, oracle=name in ORACLE_CELLS,
                             **asdict(c)))
    write_csv(destination / "design.csv", rows)
    with (destination / "design.json").open("w") as output:
        json.dump(dict(coverage=coverage, rows=rows, train_seeds=TRAIN_SEEDS,
                       explore_seeds=EXPLORE_SEEDS, workers_max=MAX_WORKERS), output, indent=2)
        output.write("\n")


def replay(cell, seed, split, raw, oracle=False):
    cpu, wall = process_time(), perf_counter()
    evaluation = Evaluation(cell, seed, "slot")
    ep = evaluation.ep
    observed, choices = {}, {}
    for branch in BRANCHES:
        correct = branch == "correct"
        plans = {key: arm_plan(ep, *key, correct) for key in MAIN_OPTIONS}
        baseline = evaluation.score(plans["L1", (3, 0)])
        if correct:
            for key in M2_OPTIONS:
                radio = key[1][:2]
                choices[key] = arm_choice(ep, key[1], plans["L1", radio].hint_slot)
            for key, plan in plans.items():
                if key[0] == "L4":
                    observed[label(key)] = observations(ep, plan, key[1][0])

        def score(key, plan, **extra):
            for w, window in enumerate(COHORT_W):
                write_record(raw, "candidate", split, seed, branch=branch, arm=key[0],
                             knobs=key[1], window_ms=window, plan=asdict(plan),
                             **extra, **metrics(evaluation, plan, w, baseline[w]))

        for key, plan in plans.items():
            score(key, plan)
        for key, selected in choices.items():
            score(key, plans[selected], selected_arm=selected[0])

        if oracle:
            copy, certificate = choose_oracle(evaluation, {key: plans[key] for key in OPTIONS})
            extended, union_certificate = extend_oracle(
                evaluation, copy, certificate, {key: plans[key] for key in MAIN_OPTIONS if key[0] == "L5"})
            for kind, winners, proof in ((COPY_ORACLE, copy, certificate),
                                         (EXTENDED_ORACLE, extended, union_certificate)):
                for w, (key, plan, _) in enumerate(winners):
                    write_record(raw, ORACLE_KINDS[kind], split, seed, branch=branch,
                                 window_ms=COHORT_W[w], choice=label(key), plan=asdict(plan),
                                 oracle_upper_bound=proof["upper_bound"][w], oracle_exact=proof["exact"][w],
                                 **metrics(evaluation, plan, w, baseline[w]))
            write_record(raw, "sanity", split, seed, branch=branch, **certificate)
            write_record(raw, "extended_sanity", split, seed, branch=branch, **union_certificate)
    radio_hash, input_hash = sha256(), sha256()
    for array in (ep.delta, ep.slow, ep.mcs, ep.capacity, *ep.rival_mcs):
        radio_hash.update(array.tobytes())
    for array in (ep.releases, ep.sizes, ep.deadlines, *ep.windows):
        input_hash.update(array.tobytes())
    write_record(raw, "episode", split, seed, observations=observed,
                 radio_sha256=radio_hash.hexdigest(), input_sha256=input_hash.hexdigest(),
                 slot_evaluations=evaluation.eval_count, cpu_s=process_time()-cpu, wall_s=perf_counter()-wall)


def run_cell(cell, seeds, output, oracle):
    cpu, wall = process_time(), perf_counter()
    name = cell_id(cell)
    final = output / f"{name}.jsonl.gz"
    if final.exists():
        raise FileExistsError(final)
    partial = output / f"{name}.partial.gz"
    with gzip.open(partial, "xt", compresslevel=1) as raw:
        raw.write(json.dumps(dict(kind="cell", schema="M2-v1", cell=name, region=cell.region,
                                  configuration=asdict(cell), has_oracle=oracle)) + "\n")
        for seed in seeds:
            split = "train" if seed in TRAIN_SEEDS else "explore"
            replay(cell, seed, split, raw, oracle=oracle and split == "explore")
            raw.flush()
    partial.rename(final)
    return dict(cell=name, region=cell.region, oracle=oracle,
                cpu_s=process_time()-cpu, wall_s=perf_counter()-wall, seeds=len(seeds))


def run(args):
    source = json.loads(args.design.read_text())
    if source["train_seeds"] != list(TRAIN_SEEDS) or source["explore_seeds"] != list(EXPLORE_SEEDS):
        raise ValueError("Unexpected train/explore seed manifests")
    all_cells = {cell_id(cell): cell for cell in design()}
    rows = {row["cell"]: row for row in source["rows"]}
    if len(rows) != len(source["rows"]):
        raise ValueError("Duplicate cells in design")
    selected = args.cells or tuple(rows)
    seeds = tuple(args.seeds if args.seeds is not None else (*TRAIN_SEEDS, *EXPLORE_SEEDS))
    if not set(seeds).issubset((*TRAIN_SEEDS, *EXPLORE_SEEDS)) or len(seeds) != len(set(seeds)):
        raise ValueError("This M2 runner only accepts unique train and explore seeds")
    args.output.mkdir(parents=True, exist_ok=False)
    raw = args.output / "raw"
    raw.mkdir()
    started = perf_counter()
    start = perf_counter()
    progress = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        work = {pool.submit(run_cell, all_cells[cell], seeds, raw,
                            rows[cell]["oracle"] and not args.no_oracle): cell for cell in selected}
        for future in as_completed(work):
            result = future.result()
            progress.append(result)
            print(json.dumps(result), flush=True)
            write_csv(args.output / "timing.csv", progress)
    print(json.dumps(dict(cells=len(progress), workers=args.workers,
                          max_cell_wall_s=max(r["wall_s"] for r in progress),
                          total_cpu_s=sum(r["cpu_s"] for r in progress),
                          wall_s=perf_counter() - started)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cli = parser.add_subparsers(required=True, dest="command")
    spec = cli.add_parser("design")
    spec.add_argument("output", type=Path)
    execute = cli.add_parser("run")
    execute.add_argument("--design", type=Path, required=True)
    execute.add_argument("--cells", nargs="+")
    execute.add_argument("--seeds", nargs="+", type=int)
    execute.add_argument("--workers", type=int, required=True, choices=range(1, MAX_WORKERS+1))
    execute.add_argument("--output", type=Path, required=True)
    execute.add_argument("--no-oracle", action="store_true")
    args = parser.parse_args()
    if args.command == "design":
        write_design(args.output)
    else:
        run(args)


if __name__ == "__main__":
    main()

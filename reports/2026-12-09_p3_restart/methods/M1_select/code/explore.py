"""Replay the ladder's unchanged candidate policies on allowed explore seeds."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
import gzip
import json
from pathlib import Path
from time import perf_counter

from m1_data import EXPLORE, MAIN_OPTIONS, REFERENCE, add_data_arguments, cell_names
from p3m.coupling import Evaluation
from p3m.ladder import BRANCHES, GRIDS, LadderCell, arm_plan
from p3m.mobility import COHORT_W
from runs.ladder import cell_id, label, metrics, observations, write_record


def replay(cell, seed, output):
    evaluation = Evaluation(cell, seed, "slot")
    ep = evaluation.ep
    snapshots = {}
    for branch in BRANCHES:
        baseline = evaluation.score(arm_plan(ep, "L1", GRIDS["L1"][0], branch == "correct"))
        for key in MAIN_OPTIONS:
            plan = arm_plan(ep, *key, branch == "correct")
            if branch == "correct" and key[0] == "L0" and key[1] in REFERENCE:
                snapshots[label(key)] = observations(ep, plan, key[1][0], include_handover=True)
            for w, window in enumerate(COHORT_W):
                write_record(output, "candidate", "explore", seed, arm=key[0], knobs=key[1],
                             branch=branch, window_ms=window, plan=asdict(plan),
                             **metrics(evaluation, plan, w, baseline[w]))
    write_record(output, "episode", "explore", seed, observations=snapshots)


def run_batch(cell, seeds, raw_dir):
    name = cell_id(cell)
    destination = raw_dir / f"{name}_{seeds[0]}_{seeds[-1]}.jsonl.gz"
    if destination.exists():
        return name, seeds, "already present", 0.0
    start = perf_counter()
    temporary = destination.with_suffix(".partial")
    with gzip.open(temporary, "wt", compresslevel=1) as output:
        output.write(json.dumps(dict(kind="cell", cell=name, region=cell.region,
                                     split="explore", configuration=asdict(cell), schema=6)) + "\n")
        for seed in seeds:
            replay(cell, seed, output)
    temporary.rename(destination)
    return name, seeds, "completed", perf_counter() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_data_arguments(parser)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--seeds", type=int, nargs="+", default=EXPLORE)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 1 <= args.workers <= 4 or not 1 <= args.batch_size <= len(EXPLORE):
        parser.error("worker cap is four and batch size must be positive")
    if set(args.seeds) - set(EXPLORE) or len(set(args.seeds)) != len(args.seeds):
        parser.error("exploration replay accepts only distinct explore seeds")
    names = cell_names(args.cells)
    cells = {}
    for directory in args.raw_dir:
        candidates = [directory] if directory.is_file() else sorted(directory.glob("*.jsonl.gz"))
        for path in candidates:
            with gzip.open(path, "rt") as source:
                header = json.loads(next(source))
            if names is None or header["cell"] in names:
                cells[header["cell"]] = LadderCell(**header["configuration"])
    if not cells or (names is not None and cells.keys() != names):
        parser.error("could not find all cell headers")
    args.output.mkdir(parents=True, exist_ok=True)
    seeds = sorted(args.seeds)
    batches = [seeds[i:i + args.batch_size] for i in range(0, len(seeds), args.batch_size)]
    with ProcessPoolExecutor(max_workers=args.workers) as workers:
        futures = [workers.submit(run_batch, cell, batch, args.output)
                   for batch in batches for cell in cells.values()]
        for result in as_completed(futures):
            print(*result.result(), flush=True)


if __name__ == "__main__":
    main()

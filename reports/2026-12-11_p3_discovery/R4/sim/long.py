"""D3b frozen designs, length-specific seeds, and checkpointed shard execution."""
import argparse
import csv
import multiprocessing
import os
import resource
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from design import ARMS, Design, ROOT, model, pilot_candidates
from run import simulate_regime, traces

ROLES = {16: ("sweep_long16", 1617531), 64: ("sweep_long64", 6417531)}
INTEGER = ("fps", "deadline_ms", "low_mbps", "high_mbps", "offered_high", "n_ue",
           "bandwidth_mhz", "scs_khz", "prbs", "mcs", "stress", "grid_radio_i", "grid_gpu_i")
DECIMAL = ("bg", "cv", "rtt_near_ms", "rtt_far_ms", "gpu_bg")


def load_designs(path=ROOT / "inputs/design_d3.csv"):
    designs = {}
    with path.open() as f:
        for row in csv.DictReader(f):
            row.update({key: int(row[key]) for key in INTEGER})
            row.update({key: float(row[key]) for key in DECIMAL})
            d = Design(**row)
            if d.id in designs:
                raise ValueError(f"Repeated design ID {d.id}")
            designs[d.id] = d
    if (sum(d.panel == "sobol" for d in designs.values()),
            sum(d.panel == "grid" for d in designs.values())) != (1024, 81):
        raise ValueError("D3 coverage changed")
    return designs


def sessions_for(n4, seconds):
    return max(20, (4 * n4 + seconds - 1) // seconds)


def worker_limit(seconds):
    resource.setrlimit(resource.RLIMIT_CPU, (seconds, seconds))


def run_one(design, job, out, pilot):
    seconds, n = int(job["release_seconds"]), int(job["n_sessions"])
    role, seed = ("pilot_long64", 6417530) if pilot else ROLES[seconds]
    begin = time.time()
    result = simulate_regime(design, role, out, (n,), seconds, seed, timing_only=pilot)
    return {**job, "start_epoch": begin, "end_epoch": time.time(),
            **dict(zip(("worker_cpu_s", "worker_wall_s", "worker_max_kib"), result[2:]))}


def run(args):
    designs = load_designs()
    with args.regimes.open() as f:
        jobs = list(csv.DictReader(f))
    keys = [(j["kind"], j["release_seconds"], j["id"]) for j in jobs]
    if len(keys) != len(set(keys)) or not jobs:
        raise ValueError("Empty or duplicate jobs in shard")
    if len({key[0] == "pilot" for key in keys}) != 1:
        raise ValueError("Keep pilot jobs in a separate shard")
    if not 1 <= args.workers <= min(len(os.sched_getaffinity(0)), 30):
        raise ValueError(f"Worker count outside CPU allocation: {args.workers}")
    worker_cpu_limit = (args.cpu_budget - 30) // args.workers
    if worker_cpu_limit < 1:
        raise ValueError(f"CPU budget {args.cpu_budget} too small")
    resource.setrlimit(resource.RLIMIT_CPU, (30, resource.RLIM_INFINITY))
    traces()  # Parse once and share read-only arrays with the forked workers.
    args.out.mkdir(parents=True, exist_ok=True)
    manifest = args.out / "timings.csv"
    if manifest.exists():
        with manifest.open() as f:
            existing = list(csv.DictReader(f))
        already = {(row["kind"], row["release_seconds"], row["id"]) for row in existing}
        if len(already) != len(existing) or not already.issubset(keys):
            raise ValueError("Checkpoint manifest does not match assigned jobs")
    else:
        already = set()
    pending = []
    for job, key in zip(jobs, keys, strict=True):
        kind, seconds, rid = key
        out = args.out / kind / seconds
        out.mkdir(parents=True, exist_ok=True)
        if key in already:
            if kind != "pilot" and not (out / f"{rid}.npz").is_file():
                raise ValueError(f"Manifest references missing checkpoint: {key}")
            continue
        if (out / f"{rid}.npz").exists():
            raise ValueError(f"Checkpoint without timing row: {key}")
        pending.append((designs[rid], job, out, kind == "pilot"))
    fields = [*jobs[0], "start_epoch", "end_epoch", "worker_cpu_s", "worker_wall_s", "worker_max_kib"]
    print(f"START count={len(jobs)} pending={len(pending)} workers={args.workers} "
          f"cpu_budget_s={args.cpu_budget}", flush=True)
    with manifest.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        if not already:
            writer.writeheader()
        with ProcessPoolExecutor(max_workers=args.workers,
                                 mp_context=multiprocessing.get_context("fork"),
                                 initializer=worker_limit, initargs=(worker_cpu_limit,)) as pool:
            futures = [pool.submit(run_one, *task) for task in pending]
            for i, future in enumerate(as_completed(futures), 1):
                row = future.result()
                writer.writerow(row)
                f.flush()
                print(f"CHECKPOINT {i}/{len(pending)} {row['kind']} "
                      f"{row['release_seconds']} {row['id']} sessions={row['n_sessions']} "
                      f"cpu_s={row['worker_cpu_s']:.3f} wall_s={row['worker_wall_s']:.3f}", flush=True)
    print("DONE", flush=True)


def setup(args):
    designs = load_designs()
    with args.baseline.open() as f:
        counts = {}
        for row in csv.DictReader(f):
            rid, arm = row["id"], row["arm"]
            d = designs[rid]
            counts.setdefault(d.id, {})
            if arm in counts[d.id]:
                raise ValueError(f"Repeated arm {rid} {arm}")
            counts[d.id][arm] = (int(row["n_sessions"]), float(row["worker_cpu_s"]))
    if counts.keys() != designs.keys() or any(
        set(values) != set(ARMS) or len(set(values.values())) != 1 for values in counts.values()
    ):
        raise ValueError("Baseline has missing IDs, arms or inconsistent counts")
    config = []
    gpu = traces()
    for d in designs.values():
        n4, cpu = next(iter(counts[d.id].values()))
        loads = model(d, bool(d.offered_high), False, gpu)
        config.append(dict(id=d.id, panel=d.panel, app=d.app, n4=n4, cpu4=cpu,
                           n16=sessions_for(n4, 16), n64=sessions_for(n4, 64),
                           rho_radio=loads["rho_radio"], rho_gpu=loads["rho_gpu"]))
    config_by_id = {r["id"]: r for r in config}
    pilot = [dict(kind="pilot", id=d.id, release_seconds=64, n_sessions=config_by_id[d.id]["n64"])
             for d in pilot_candidates(designs.values())[:5]]
    light = min((r for r in config if r["app"] == "AR"),
                key=lambda r: (max(r["rho_radio"], r["rho_gpu"]), r["id"]))
    checks = [dict(kind="cross", id=rid, release_seconds=64, n_sessions=config_by_id[rid]["n64"])
              for rid in ("S0331", "S0798", light["id"])]
    for name, rows in (("session_plan.csv", config), ("pilot.txt", pilot), ("cross.txt", checks)):
        with (ROOT / "inputs" / name).open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True)
    planning = sub.add_parser("setup")
    planning.add_argument("baseline", type=Path)
    planning.set_defaults(action=setup)
    execution = sub.add_parser("run")
    execution.add_argument("regimes", type=Path)
    execution.add_argument("--out", type=Path, required=True)
    execution.add_argument("--workers", type=int, required=True)
    execution.add_argument("--cpu-budget", type=int, required=True)
    execution.set_defaults(action=run)
    args = parser.parse_args()
    args.action(args)

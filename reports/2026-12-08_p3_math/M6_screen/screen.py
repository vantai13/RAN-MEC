"""Run the M6 paired E3 screen using the reviewed M5 simulator."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, replace
from functools import cache
from hashlib import sha256
from itertools import product
import json
from math import ceil
import os
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from time import perf_counter, process_time

sys.dont_write_bytecode = True
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(variable, "1")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "M5_v2"))

import numpy as np
import scipy

from p3m.config import xr_load
from p3m.metrics import frame_losses
from p3m.oracle import Oracle
from p3m.sim import Episode
from runs.e3 import edge_actions, fingerprint as m5_fingerprint, identity
from runs.e3_config import E3_TEST, REGIMES, scenario_for, settings
from runs.panel import effective_spec, scheduler_panel

WINDOWS = (200, 100)
LOADS = (0.7, 0.9, 1.0, 1.1)
COMPETITORS = (1, 4)
LEVELS = ("I0", "I0+C", "I1", "I2", "E")
CASES = ("control", "cutover")
DEFAULT_SEEDS = 10
PILOT_SEED_START = 49000
# The per-solve wall cap bounds the oracle tail; the M5 solver falls back to LP.
ORACLE_OPTIONS = dict(node_limit=48, max_edges=60000, time_limit=3)
EXACT = ("MILP", "witness-optimal")


def variants():
    g1, g2, g3, g5, g6 = (settings(g) for g in ("G1", "G2", "G3", "G5", "G6"))
    a, b = "g1_delta_a_ms", "g1_delta_b_ms"
    yield "G1", "nominal", {a: g1[a][0], b: g1[b][0]}
    yield "G1", "max-gap", {a: max(g1[a]), b: min(g1[b])}
    for generator, values, key, magnitudes in (
        ("G2", g2, "g2_overlap_ms", (g2["g2_overlap_ms"][0], max(g2["g2_overlap_ms"]))),
        ("G3", g3, "g3_break_ms", (7, 159)),
        ("G5", g5, "g5_intra_ratio", (2, 3)),
        ("G6", g6, "g6_hold_ms", (5, 20)),
    ):
        for value in magnitudes:
            if value not in values[key]:
                raise ValueError(f"{key}={value} is missing from the M5 parameter grid")
            yield generator, f"{key}={value}", {**{k: v[0] for k, v in values.items()}, key: value}
    yield "G4", "nominal", {k: v[0] for k, v in settings("G4").items()}


def manifest():
    for regime, (generator, variant, parameters), load, competitors in product(
            REGIMES, variants(), LOADS, COMPETITORS):
        yield dict(regime=regime, generator=generator, variant=variant, parameters=parameters,
                   load=load, competitors=competitors, clock="arrival", harq=False)


def pilot_jobs(jobs):
    # Stress the largest bandwidth/VR burst, overlap with duplicate traffic,
    # source expiry, and the one-rival light end.
    def select(regime, generator, variant, load, competitors):
        return next(j for j in jobs if
                    (j["regime"], j["generator"], j["variant"], j["load"], j["competitors"]) ==
                    (REGIMES[regime], generator, variant, load, competitors))
    return [
        select(1, "G5", "g5_intra_ratio=3", 1.1, 4),
        select(2, "G2", "g2_overlap_ms=20", 1.1, 4),
        select(1, "G3", "g3_break_ms=159", 1.1, 4),
        select(0, "G1", "nominal", 0.7, 1),
    ]


def scenario(job):
    params = job["parameters"]
    overrides = [key for key, nominal in settings(job["generator"]).items() if params[key] != nominal[0]]
    axis = overrides[0] if overrides else None
    base = scenario_for({**job, "axis": axis, "magnitude": params.get(axis)})
    slot = base.radio.slot_ms
    traffic = base.traffic
    if job["generator"] == "G1":
        traffic = replace(traffic, path_a=round(params["g1_delta_a_ms"] / slot),
                          path_b=round(params["g1_delta_b_ms"] / slot))
    end = traffic.cutover + round(max(WINDOWS) / slot) + 1
    # Generate nominal releases beyond the inclusive endpoint so negative
    # jitter can move a frame into the window without boundary clipping.
    source_end = end + traffic.frame_jitter + 1
    deadline = max(traffic.deadline, traffic.rival_deadline)
    path = max(traffic.path_a, traffic.path_b, traffic.competitor_path)
    flush = traffic.hold_flush if traffic.generator == "G6" else 0
    stop = max(source_end + flush, traffic.cutover + traffic.downtime + 1) + path + deadline
    traffic = replace(traffic, offered_stop=source_end, competitor_stop=source_end)
    lending = replace(base.lending, end=end, budget=end - traffic.cutover)
    return replace(base, traffic=traffic, lending=lending, score_end=end, stop=stop)


def window_bounds(base, ms):
    return base.traffic.cutover - base.traffic.deadline, base.traffic.cutover + round(ms / base.radio.slot_ms)


def window_units(episode, ms):
    lower, upper = window_bounds(episode.scenario, ms)
    selected = {}
    for unit, members in episode.units.items():
        packet = next(iter(members.values()))[0]
        if lower <= packet.release <= upper:
            selected[unit] = members
    return selected


def policy_panel(base):
    specs = {spec.name: spec for _, spec in scheduler_panel(base, nr=True)}
    margin = base.radio.rbg_size
    selected = {
        "I0": ("EXP-rule-2@1", "PF-default@1"),
        "I0+C": ("LEND-RR-fixed-priority-0@2",),
        "I1": (f"shed-{margin}@2", "EDF-drop-530@2"),
        "I2": ("PLAN-MPC-mean-delay2@1",),
    }
    actions = ["pace-2x"]
    if base.traffic.path_a > base.traffic.path_b:
        actions.append("delay-path-difference")
    if base.traffic.generator == "G2":
        actions.append("dedup")
    return {**{name: (level, specs[name], "unchanged") for level, names in selected.items() for name in names},
            **{f"E/{action}/{selected['I1'][0]}": ("E", specs[selected["I1"][0]], action) for action in actions}}


def frame_inventory(episode):
    """Frame release and source bytes, ignoring replica copies and shifted IDs."""
    frames = defaultdict(dict)
    for packet in episode.packets:
        if packet.frame is not None:
            frames[packet.ue, packet.frame, packet.release][packet.logical] = packet.size
    return {key: tuple(members.values()) for key, members in frames.items()}


def rival_packets(episode):
    return [(p.ue, p.frame, p.release, p.arrival, p.deadline, p.size, p.kind)
            for p in episode.packets if p.ue]


def paired_inputs(control, cutover):
    if replace(cutover.scenario, traffic=replace(cutover.scenario.traffic, generator="none")) != control.scenario:
        raise ValueError("Scenario pair differs beyond generator")
    if control.seed != cutover.seed or control.trace != cutover.trace:
        raise ValueError("Seed or channel mismatch")
    if rival_packets(control) != rival_packets(cutover):
        raise ValueError("Competitor input mismatch")
    a, b = map(frame_inventory, (control, cutover))
    if a.keys() != b.keys():
        raise ValueError("Frame source identities or release times changed")
    resized = [key for key in a if a[key] != b[key]]
    generator = cutover.scenario.traffic.generator
    first_new = next((key for key in a if key[0] == 0 and key[2] >= cutover.scenario.traffic.cutover), None)
    expected = [first_new] if generator == "G5" and first_new is not None else []
    if resized != expected:
        raise ValueError("Unexpected frame size changes")
    if resized:
        key = resized[0]
        if sum(b[key]) != round(sum(a[key]) * cutover.scenario.traffic.intra_ratio):
            raise ValueError("Incorrect G5 frame size ratio")

    def arrivals_before(episode):
        traffic = episode.scenario.traffic
        earliest = traffic.cutover - (traffic.hold_slots if generator == "G4" else 0)
        return [(p.frame, p.release, p.arrival, p.deadline, p.size)
                for p in episode.packets if not p.ue and p.release < earliest and p.id not in episode.omitted]

    if arrivals_before(control) != arrivals_before(cutover):
        raise ValueError("Protected arrivals changed before the mechanism can act")
    return dict(protected_frames=sum(key[0] == 0 for key in a),
                competitor_frames=sum(key[0] != 0 for key in a), resized_frames=resized)


def score_frames(episode, result, cache):
    causes = {tuple(row["unit"]): row["reason"]
              for row in frame_losses(episode, result, causes=cache)}
    frames = []
    for unit, members in episode.units.items():
        p = next(iter(members.values()))[0]
        frames.append(dict(ue=p.ue, frame=unit[1], release=p.release,
                           met=unit not in causes, cause=causes.get(unit)))
    return frames


def evaluate_arm(episode, panel, *, control):
    warm = episode.warmup()
    caches = {"unchanged": (episode, warm, {})}
    scored = {}
    executions = {}
    for name, (level, spec, action) in panel.items():
        if control:
            action = "unchanged"
        if action not in caches:
            alternative = next(alt for label, alt in edge_actions(episode) if label == action)
            caches[action] = (alternative, alternative.warmup(), {})
        alt, initial, diagnostics = caches[action]
        key = action, effective_spec(spec, alt.scenario)
        if key not in executions:
            result = alt.run(spec, warm=initial)
            executions[key] = (score_frames(alt, result, diagnostics), result.plan_modes)
        frames, modes = executions[key]
        scored[name] = dict(level=level, action=action, frames=frames, mpc_modes=modes)
    return scored, warm


def frontier(episode, warm, scores, window):
    lower, upper = window_bounds(episode.scenario, window)
    units = window_units(episode, window)
    selected = replace(episode, units=units)
    packets, required, (p_done, c_done), rates = selected.oracle_data(warm=warm)
    s = episode.scenario
    protected = sum(unit[0] == 0 for unit in units)
    witnesses = set()
    for row in scores.values():
        outcomes = [f for f in row["frames"] if lower <= f["release"] <= upper and f["met"]]
        witnesses.add((sum(f["ue"] == 0 for f in outcomes), sum(f["ue"] != 0 for f in outcomes)))
    points = {}
    problem = None
    for target in sorted({c for _, c in witnesses}, reverse=True):
        witness = max(p for p, c in witnesses if c >= target)
        if witness == protected:
            bound, mode = protected, "witness-optimal"
        else:
            if problem is None:
                problem = Oracle(packets, s.radio, episode.trace, s.t0, s.stop, frames=True,
                                 required=required, rho_override=rates)
            solve_start = process_time()
            answer = problem.solve(competitor_min=max(0, target - c_done), **ORACLE_OPTIONS)
            solve_cpu = process_time() - solve_start
            if answer.bound is None:
                raise ValueError(f"Infeasible oracle at {s.traffic.generator}, seed {episode.seed}, "
                                 f"W={window}, floor {target}; scheduler witness {witness}")
            bound, mode = p_done + int(round(answer.bound)), answer.mode
            if bound < witness or bound > protected:
                raise ValueError(f"Oracle {bound} outside witness/offered [{witness}, {protected}]")
            points[str(target)] = dict(bound=bound, witness=witness, mode=mode, cpu_seconds=solve_cpu)
            continue
        points[str(target)] = dict(bound=bound, witness=witness, mode=mode, cpu_seconds=0.0)
    return points


def one_cell(job, seeds):
    start, cpu = perf_counter(), process_time()
    base = scenario(job)
    panel = policy_panel(base)
    data = []
    for seed in seeds:
        seed_cpu = process_time()
        trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
        loaded, capacity, minimum, attainable = xr_load(base, trace, job["load"])
        cutover = Episode.build(loaded, seed, trace=trace)
        control = Episode.build(replace(loaded, traffic=replace(loaded.traffic, generator="none")),
                                seed, trace=trace)
        input_diff = paired_inputs(control, cutover)
        arms = {}
        for case, ep in zip(CASES, (control, cutover), strict=True):
            scores, warm = evaluate_arm(ep, panel, control=case == "control")
            arms[case] = dict(policies=scores, oracle={str(ms): frontier(ep, warm, scores, ms) for ms in WINDOWS})
        data.append(dict(seed=seed, input_diff=input_diff, trace_sha256=identity(trace),
                         target_load_attainable=attainable, xr_only_load=minimum,
                         reference_capacity_bytes_per_slot=capacity,
                         cpu_seconds=process_time() - seed_cpu, arms=arms))
    return dict(job=job, configuration=asdict(base),
                windows={str(ms): window_bounds(base, ms) for ms in WINDOWS},
                panel={name: dict(level=level, spec=asdict(spec), edge_action=action)
                       for name, (level, spec, action) in panel.items()},
                seeds=data, cpu_seconds=process_time() - cpu, wall_seconds=perf_counter() - start)


@cache
def fingerprint():
    return identity(dict(screen=sha256(Path(__file__).read_bytes()).hexdigest(), m5=m5_fingerprint(),
                         numpy=np.__version__, scipy=scipy.__version__,
                         python=list(sys.version_info[:3])))


def atomic_create(path, record):
    # Link publishes an already-fsynced file without replacing a concurrently
    # published result. An interrupted worker leaves only an ignored .tmp.
    with NamedTemporaryFile("w", dir=path.parent, prefix=path.stem + ".", suffix=".tmp", delete=False) as f:
        temporary = Path(f.name)
        try:
            json.dump(record, f, allow_nan=False, separators=(",", ":"))
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
            try:
                os.link(temporary, path)
            except FileExistsError:
                return False
            return True
        finally:
            temporary.unlink()


def cell_task(job, seeds, pilot, out, signature):
    key = dict(job=job, seeds=list(seeds), pilot=pilot)
    path = out / f"{job['regime']}_{job['generator']}_{identity(key)[:16]}.json"
    if not path.exists():
        record = one_cell(job, seeds)
        if atomic_create(path, dict(**record, design=key, fingerprint=signature)):
            return path.name, record["cpu_seconds"], "complete"
    old = json.loads(path.read_text())
    if (old.get("design") != key or old.get("fingerprint") != signature or old.get("job") != job
            or [item["seed"] for item in old["seeds"]] != key["seeds"]):
        raise ValueError(f"Incompatible checkpoint: {path}")
    return path.name, old["cpu_seconds"], "resume"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("manifest", "pilot", "run"))
    parser.add_argument("--out", type=Path)
    parser.add_argument("--seeds", type=int, default=DEFAULT_SEEDS, choices=(6, 10))
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--shard", type=int, default=0)
    args = parser.parse_args()
    if args.workers < 1 or not 0 <= args.shard < args.shards:
        parser.error("invalid worker or shard count")
    design = list(manifest())
    pilot = args.mode == "pilot"
    if pilot:
        design = pilot_jobs(design)
    seeds = tuple(range(PILOT_SEED_START, PILOT_SEED_START + args.seeds)) if pilot else E3_TEST[:args.seeds]
    jobs = design[args.shard::args.shards]
    if args.mode == "manifest":
        for job in jobs:
            print(json.dumps(dict(job=job, seeds=seeds, pilot=False), sort_keys=True))
        return

    out = args.out or ROOT / ("pilot" if pilot else "raw")
    out.mkdir(parents=True, exist_ok=True)
    signature = fingerprint()
    if args.workers == 1:
        for i, job in enumerate(jobs, 1):
            print(i, len(jobs), *cell_task(job, seeds, pilot, out, signature), flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            tasks = [pool.submit(cell_task, job, seeds, pilot, out, signature) for job in jobs]
            for i, task in enumerate(as_completed(tasks), 1):
                print(i, len(jobs), *task.result(), flush=True)


if __name__ == "__main__":
    main()

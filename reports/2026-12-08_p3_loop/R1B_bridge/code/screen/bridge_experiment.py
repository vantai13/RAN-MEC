"""Paired R1B mixed-clock screen, with the M10 production designs read in place."""

from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from csv import DictWriter
from dataclasses import replace
from functools import cache
from itertools import product
from json import dumps, loads
from pathlib import Path
from resource import RUSAGE_SELF, getrusage
from time import perf_counter, process_time

from screen import scenario, settings

from p3m.config import Bridge, WORKSPACE, realized_xr_load, xr_load
from p3m.metrics import on_time
from p3m.policies import Spec
from p3m.sim import Episode
from runs.panel import scheduler_panel

TRAIN = range(18000, 18010)
TEST = range(28000, 28010)
PILOT = (49000,)
OFFSETS = (0, 1, 2, 5)
WINDOWS = (100, 200)
LOADS = (0.7, 0.9, 1.1)
MANIFEST = WORKSPACE / "M10_v23/screen/production_manifest_6.jsonl"
FIELDS = ("cell", "regime", "generator", "variant", "load", "competitors", "offset_ms", "cn_ms")


def designs(manifest):
    source = [loads(line)["job"] for line in manifest.read_text().splitlines()]
    by_design = {}
    for job in source:
        key = dumps({k: v for k, v in job.items() if k != "clock"}, sort_keys=True)
        by_design.setdefault(key, set()).add(job["clock"])
    assert len(source) == 592 and len(by_design) == 296
    assert all(clocks == {"arrival", "release"} for clocks in by_design.values())
    return [dict(loads(key), clock="release", cell=i)
            for i, key in enumerate(sorted(by_design)) if loads(key)["load"] in LOADS]


def select_cells(jobs, scope):
    if scope == "premise-full":
        return [job for job in jobs if job["generator"] in ("G1", "G3", "G4", "G6") and job["load"] >= .9]
    if scope == "full":
        return jobs
    if scope == "pilot":
        candidate = max(jobs, key=lambda j: (
            j["regime"] == "urban_micro_cg_g1", j["load"], j["competitors"],
            j["generator"] == "G4", j["variant"] == "long-hold"))
        return [candidate]
    # One source-qualified M10 variant for each regime/generator/load/rival stratum.
    # Rotate across variants independently of simulation outcomes.
    strata = {}
    for j in jobs:
        key = (j["regime"], j["generator"], j["load"], j["competitors"])
        strata.setdefault(key, []).append(j)
    result = []
    regimes = sorted({j["regime"] for j in jobs})
    for (regime, generator, load, n), cells in sorted(strata.items()):
        index = regimes.index(regime) + LOADS.index(load) + int(n == 4)
        result.append(sorted(cells, key=lambda j: j["variant"])[index % len(cells)])
    if scope == "premise-local":
        return [j for j in result if j["load"] >= .9 and j["generator"] in ("G1", "G3", "G4", "G6")]
    return result


def slots(scenario, ms):
    return round(ms / scenario.radio.slot_ms)


@cache
def base_scenario(job_key):
    return scenario(loads(job_key))


def episode_inputs(job, seed):
    base = base_scenario(dumps(job, sort_keys=True))
    trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
    loaded, capacity, xr_floor, feasible = xr_load(base, trace, job["load"])
    return loaded, trace, capacity, xr_floor, feasible


def nominal_cn(base):
    g = base.traffic.generator
    key = "g1_delta_b_ms" if g in ("G1", "G6") else "common_path_ms"
    return slots(base, settings(g)[key][0])


def frame_outcomes(episode, run):
    rows = {}
    for (ue, frame), members in episode.units.items():
        packets = tuple(p for group in members.values() for p in group)
        first = packets[0]
        budget = first.deadline + 1 - first.release
        arrival_met = all(any(p.ingress is not None and
                              run.completed.get(p.id, float("inf")) < p.ingress + budget for p in group)
                          for group in members.values())
        met = all(any(on_time(p, run.completed) for p in group) for group in members.values())
        remaining = None if first.ingress is None else first.deadline - first.ingress + 1
        rows[(ue, frame)] = (first.release, met, arrival_met, first.ingress, remaining)
    return rows


def count_window(frames, base, ms, cn=None, *, m10=False):
    traffic = base.traffic
    back = max(traffic.deadline, traffic.hold_slots if traffic.generator == "G4" else 0) if m10 else 0
    start = traffic.cutover - back
    end = traffic.cutover + slots(base, ms)
    row = dict(p_offered=0, p_met=0, p_arrival_met=0, c_offered=0, c_met=0, c_arrival_met=0,
               p_urgent=0, p_dead=0, p_no_ingress=0, p_urgent_met=0, p_fresh=0, p_fresh_met=0)
    for (ue, _), (release, met, arrival_met, ingress, remaining) in frames.items():
        if not start <= release <= end:
            continue
        prefix = "c" if ue else "p"
        row[f"{prefix}_offered"] += 1
        row[f"{prefix}_met"] += met
        row[f"{prefix}_arrival_met"] += arrival_met
        if not ue and cn is not None:
            if ingress is None:
                row["p_no_ingress"] += 1
            elif remaining <= 0:
                row["p_dead"] += 1
            elif remaining < traffic.deadline - cn:
                row["p_urgent"] += 1
                row["p_urgent_met"] += met
            else:
                row["p_fresh"] += 1
                row["p_fresh_met"] += met
    return row


def pair(loaded, trace, seed, bridge, spec, stale_edge=False, *, log=False, cache_runs=None):
    traffic = replace(loaded.traffic, stale_edge=stale_edge)
    altered = replace(loaded, traffic=traffic, bridge=bridge)
    outcomes = []
    for is_control in (True, False):
        scenario = altered
        if is_control:
            control = replace(traffic, generator="none")
            scenario = replace(altered, traffic=control,
                               bridge=replace(bridge, window=0, extra_offset=0, hold_budget=None))
        key = scenario, spec
        if cache_runs is not None and key in cache_runs:
            outcomes.append(cache_runs[key])
            continue
        episode = Episode.build(scenario, seed, trace=trace)
        run = episode.run(spec, log=log and not is_control)
        result = (episode, run, frame_outcomes(episode, run))
        if cache_runs is not None:
            cache_runs[key] = result
        outcomes.append(result)
    return outcomes


def paired_rows(job, seed, offset, loaded, cn, outcomes, extra):
    (ctrl_ep, _, control), (_, _, cutover) = outcomes
    for ms in WINDOWS:
        row = {k: job[k] for k in FIELDS[:6]}
        row.update(offset_ms=offset, cn_ms=cn * loaded.radio.slot_ms, seed=seed, window_ms=ms, **extra)
        for name, frames in (("control", control), ("cutover", cutover)):
            counts = count_window(frames, loaded, ms, cn)
            lookback = count_window(frames, loaded, ms, cn, m10=True)
            row.update({f"{name}_{k}": value for k, value in counts.items()})
            row.update({f"{name}_m10_{k}": lookback[k] for k in ("p_met", "p_offered", "c_met", "c_offered")})
        assert row["control_p_offered"] == row["cutover_p_offered"]
        assert row["control_c_offered"] == row["cutover_c_offered"]
        yield row


def premise_task(task):
    job, seed, offsets = task
    start = process_time()
    loaded, trace, capacity, xr_floor, feasible = episode_inputs(job, seed)
    spec = Spec("EDF-drop-530@1", "EDF-drop", drop_margin=530)
    tag_outcomes = pair(loaded, trace, seed, Bridge(0, tag=True), spec)
    pairing = realized_xr_load(tag_outcomes[0][0], capacity, job["load"])
    extra = dict(capacity_bytes_per_slot=capacity, xr_floor=xr_floor, attainable=feasible, **pairing)
    rows = []
    for offset in offsets:
        cn = nominal_cn(loaded) + slots(loaded, offset)
        s0 = pair(loaded, trace, seed, Bridge(cn), spec)
        rows.extend(paired_rows(job, seed, offset, loaded, cn, s0, dict(arm="S0", **extra)))
        rows.extend(paired_rows(job, seed, offset, loaded, cn, tag_outcomes, dict(arm="S2", **extra)))
    return rows, process_time() - start


def save_tasks(function, tasks, output, workers):
    start = perf_counter()
    with output.open("x", newline="") as csv_file, ProcessPoolExecutor(max_workers=workers) as pool:
        writer = None
        total_cpu = 0
        for i, (rows, cpu) in enumerate(pool.map(function, tasks), 1):
            if rows:
                if writer is None:
                    writer = DictWriter(csv_file, fieldnames=list(rows[0]))
                    writer.writeheader()
                writer.writerows(rows)
                csv_file.flush()
            total_cpu += cpu
            if i % 10 == 0 or i == len(tasks):
                print(f"units={i}/{len(tasks)} worker_cpu_s={total_cpu:.3f} wall_s={perf_counter()-start:.3f}",
                      flush=True)
    print(f"controller_peak_rss_kib={getrusage(RUSAGE_SELF).ru_maxrss}", flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("premise",))
    parser.add_argument("--scope", choices=("pilot", "premise-local", "premise-full", "local", "full"),
                        required=True)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    jobs = select_cells(designs(args.manifest), args.scope)
    seeds = PILOT if args.scope == "pilot" else TEST
    tasks = list(product(jobs, seeds, (OFFSETS,)))
    print(f"stage={args.stage} scope={args.scope} designs={len(jobs)} tasks={len(tasks)}", flush=True)
    save_tasks(premise_task, tasks, args.output, args.workers)


if __name__ == "__main__":
    main()

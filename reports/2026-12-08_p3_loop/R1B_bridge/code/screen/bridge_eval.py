"""Tune R1B on train seeds and assess paired cutover outcomes on separate seeds."""

from argparse import ArgumentParser
from collections import defaultdict
from csv import DictReader
from dataclasses import replace
from itertools import product
from json import dumps, loads
from pathlib import Path
from time import process_time

from bridge_audit import attribution, metrics_by_slot, reordering
from bridge_experiment import (LOADS, MANIFEST, OFFSETS, PILOT, TEST, TRAIN, WINDOWS, designs,
                               episode_inputs, nominal_cn, paired_rows, save_tasks, slots)
from bridge_tuning import PairedRuns, group_training, scheduler_grid, training_order, training_tables
from screen import units_in_window

from p3m.config import Bridge, realized_xr_load
from p3m.frontier import evaluate as oracle_frontier
from p3m.policies import RR
from p3m.sim import Episode

INCUMBENT = ("S0", "S0w")
FAMILIES = {
    "S0": "S0", "S0w": "S0", "S1": "S0", "S2": "S2", "S3": "S2",
    "S4": "S0", "RC0": "S0", "RC2": "S2", "RG": "S0",
}
TARGETS = ("common", "protected", "rivals")
TRAIN_TARGETS = (*TARGETS, "loss")
EGRESS_AIR_MS = (0.5, 1, 2, 3, 4, 5, 7)
HOLD_MS = (0.5, 1, 2, 3, 5, 8, 12)
WINDOW_RULES = ((1, 10), (2, 10), (1, 25), (2, 25), (5, 25), (2, 50), (5, 50))
TRAIN_PILOT = (48000,)
GENERATOR_ORDER = ("G4", "G6", "G3", "G1", "G2", "G5")


def active_arms(generator):
    return tuple(arm for arm in FAMILIES if arm != "S4" or generator == "G6")


def structural_grid(arm, offset, *, sparse=False):
    yield {}
    if arm != "S4":
        yield {"stale": True}
    candidates = {
        "S0w": [{"stale": True, "extra": extra, "window": window} for extra, window in WINDOW_RULES],
        "S1": [{"air": air} for air in EGRESS_AIR_MS],
        "S3": [{"air": air} for air in EGRESS_AIR_MS],
        "RG": [{"air": air} for air in EGRESS_AIR_MS],
        "S4": [{"hold": hold} for hold in HOLD_MS],
    }.get(arm, [])
    if sparse and candidates:
        start = 2 * OFFSETS.index(offset)
        candidates = [candidates[(start + i) % len(candidates)] for i in range(4)]
    yield from candidates


def configure(base, arm, offset, knobs):
    nominal = nominal_cn(base)
    cn = nominal + slots(base, offset)
    traffic = base.traffic
    c_protected = traffic.path_b + slots(base, offset) if arm in ("RC0", "RC2") else cn
    c_rival = traffic.competitor_path if arm in ("RC0", "RC2") else None
    if arm in ("RC0", "RC2") and c_rival is None:
        c_rival = traffic.path_a
    bridge = Bridge(
        c_protected, tag=arm in ("S2", "S3", "RC2"), tag_rivals=arm != "RC2", rival_cn=c_rival,
        window=slots(base, knobs.get("window", 0)), extra_offset=slots(base, knobs.get("extra", 0)),
        min_budget=nominal + slots(base, knobs["air"]) if arm in ("S1", "S3") and "air" in knobs else None,
        ingress_budget=slots(base, knobs["air"]) if arm == "RG" and "air" in knobs else None,
        hold_budget=slots(base, knobs["hold"]) if "hold" in knobs else None,
    )
    return cn, bridge, knobs.get("stale", False)


def reduced(jobs):
    """One rotating M10 profile/variant per generator × load × competitor combination."""
    regimes = sorted({j["regime"] for j in jobs})
    strata = defaultdict(list)
    for job in jobs:
        strata[job["generator"], job["load"], job["competitors"]].append(job)
    cells = []
    for g, load, competitors in product(GENERATOR_ORDER, LOADS, (1, 4)):
        index = GENERATOR_ORDER.index(g) + LOADS.index(load) + (competitors == 4)
        pool = sorted(strata[g, load, competitors], key=lambda job: job["variant"])
        pool = [j for j in pool if j["regime"] == regimes[index % len(regimes)]]
        cells.append(pool[(LOADS.index(load) + (competitors == 4)) % len(pool)])
    return cells


def compact(jobs):
    anchors = {"G1": ((.7, 1), (1.1, 4)), "G2": ((.7, 4), (1.1, 1)),
               "G5": ((.9, 1), (1.1, 4))}
    return [job for job in reduced(jobs) if job["generator"] not in anchors
            or (job["load"], job["competitors"]) in anchors[job["generator"]]]


def pilot_cells(jobs):
    """Use the high load, four-rival UMi design for each generator."""
    jobs = [j for j in jobs if j["load"] == 1.1 and j["competitors"] == 4
            and j["regime"] == "urban_micro_cg_g1"]
    return [max((job for job in jobs if job["generator"] == g), key=lambda j: (
        j["variant"] in ("long-hold", "g6_hold_ms=20", "g3_break_ms=159"), j["variant"]))
        for g in GENERATOR_ORDER]


def paired_choices(jobs, seeds, scope):
    if scope == "pilot":
        return list(product(pilot_cells(jobs), seeds))
    if scope == "full":
        return list(product(jobs, seeds))
    return group_training(jobs, seeds)


def objective(choices, floor, target):
    threshold = 0 if target == "protected" else floor
    return max(choices, key=lambda c: training_order(c, choices[c], threshold, target))


def reference_floor(candidates):
    return min(candidates["S0", "EDF-drop@1", "{}"][2:4])


def shortlist(path):
    groups = training_tables(path)
    chosen = {}
    for generator in GENERATOR_ORDER:
        windows = [groups[generator, 0, ms] for ms in WINDOWS]
        merged = {key: tuple(map(sum, zip(*(window[key] for window in windows), strict=True)))
                  for key in windows[0]}
        floor = sum(reference_floor(window) for window in windows)
        for arm in ("S0", "S2"):
            options = {k: v for k, v in merged.items() if k[0] == arm}
            chosen[generator, arm] = sorted({objective(options, floor, target)[1]
                                            for target in ("common", "rivals")})
    return chosen


def trained_choices(tuning_path, fit_path):
    groups = training_tables(tuning_path)
    fit = training_tables(fit_path)
    planned = {}
    for (generator, offset, ms), candidates in groups.items():
        floor = reference_floor(fit[generator, 0, ms])
        for target in TRAIN_TARGETS:
            selected = {}
            for arm in active_arms(generator):
                options = {k: v for k, v in candidates.items() if k[0] == arm}
                candidate = objective(options, floor, target)
                selected[arm] = (offset, candidate[1], candidate[2])
                if arm in INCUMBENT:
                    selected[f"{arm}_rank"] = training_order(candidate, options[candidate],
                                                            0 if target == "protected" else floor, target)
            selected["baseline"] = max(INCUMBENT, key=lambda arm: selected.pop(f"{arm}_rank"))
            planned[generator, offset, ms, target] = selected
    for generator, ms, target in product(GENERATOR_ORDER, WINDOWS, TRAIN_TARGETS):
        options = {}
        for offset in OFFSETS:
            for candidate, scores in groups[generator, offset, ms].items():
                options[(offset, *candidate)] = scores
        floor = reference_floor(fit[generator, 0, ms])
        selected, baseline_options = {}, {}
        for arm in active_arms(generator):
            choice = objective({k: s for k, s in options.items() if k[1] == arm}, floor, target)
            offset, _, spec, knobs = choice
            selected[arm] = (offset, spec, knobs)
            if arm in INCUMBENT:
                baseline_options[choice] = options[choice]
        selected["baseline"] = objective(baseline_options, floor, target)[1]
        planned[generator, "tuned", ms, target] = selected
    return planned


def execute(runs, grid, arm, offset, spec, knobs):
    cn, bridge, stale = configure(runs.base, arm, offset, loads(knobs))
    pair = runs.pair(bridge, grid[spec], stale)
    return cn, bridge, pair


def training_task(task):
    job, seed, selections, stage, sparse = task
    start = process_time()
    base, trace, _, _, _ = episode_inputs(job, seed)
    runs, grid = PairedRuns(base, trace, seed), scheduler_grid(base)
    rows = []
    if stage == "fit":
        candidates = ((arm, 0, spec, {}) for arm, spec in product(("S0", "S2"), grid))
    else:
        candidates = ((arm, offset, spec, knobs)
                      for arm, offset in product(active_arms(job["generator"]), OFFSETS)
                      for spec in selections[job["generator"], FAMILIES[arm]]
                      for knobs in structural_grid(arm, offset, sparse=sparse))
    for arm, offset, spec, knobs in candidates:
        encoded = dumps(knobs, sort_keys=True, separators=(",", ":"))
        cn, _, pair = execute(runs, grid, arm, offset, spec, encoded)
        rows.extend(paired_rows(job, seed, offset, base, cn, pair,
                                dict(arm=arm, spec=spec, knobs=encoded)))
    return rows, process_time() - start


def oracle_rows(base, trace, seed, branch, ms, rows):
    """Use one optimistic release-clock episode for all policies at each floor."""
    traffic = base.traffic
    if branch == "control":
        traffic = replace(traffic, generator="none")
    # A zero-hold G6 episode supplies the earliest possible per-PDU arrivals
    # for all tested S4 thresholds. Run the hindsight bound from slot zero.
    fastest = traffic.deadline + 1 if traffic.generator == "G6" else None
    scene = replace(base, t0=0, traffic=traffic, bridge=Bridge(0, tag=True, hold_budget=fastest))
    episode = Episode.build(scene, seed, trace=trace)
    limits = traffic.cutover, traffic.cutover + slots(base, ms)
    ep = replace(episode, units=units_in_window(episode, limits))
    witnesses = []
    for row in rows:
        p = row[f"{branch}_p_met"]
        c = row[f"{branch}_c_met"]
        witnesses.append(dict(protected_met=p, competitor_met=c, cell_met=p+c,
                              protected_offered=row[f"{branch}_p_offered"],
                              competitor_offered=row[f"{branch}_c_offered"]))
    oracle_frontier(ep, witnesses, incumbent=RR, warm=None, grid=False)
    for row, evaluated in zip(rows, witnesses, strict=True):
        for key, value in evaluated.items():
            if key.startswith("oracle_"):
                row[f"{branch}_{key}"] = value


def validation_task(task):
    job, seed, plan, use_oracle, targets = task
    start = process_time()
    base, trace, capacity, xr_floor, feasible = episode_inputs(job, seed)
    runs, grid = PairedRuns(base, trace, seed, diagnostics=True), scheduler_grid(base)
    t = base.traffic
    combos = product((*OFFSETS, "tuned"), WINDOWS, targets)
    artifacts = {}
    scored = {}
    rows = []
    for panel_offset, ms, target in combos:
        choices = plan[job["generator"], panel_offset, ms, target]
        best = choices["baseline"]
        base_cn, base_bridge, pair_base = execute(runs, grid, best, *choices[best])
        reference = pair_base[1][2]
        lo, hi = t.cutover, t.cutover + slots(base, ms)
        m10_start = lo - max(t.deadline, t.hold_slots if t.generator == "G4" else 0)
        for arm in active_arms(job["generator"]):
            offset, spec, knobs = choices[arm]
            cn, bridge, pair = execute(runs, grid, arm, offset, spec, knobs)
            control, cutover = pair
            outcome = id(cutover[1])
            if outcome not in artifacts:
                artifacts[outcome] = metrics_by_slot(cutover[0], cutover[1])
            summary_key = arm, offset, spec, knobs
            if summary_key not in scored:
                source = realized_xr_load(control[0], capacity, job["load"])
                scored[summary_key] = {row["window_ms"]: row for row in paired_rows(
                    job, seed, offset, base, cn, pair,
                    dict(arm=arm, spec=spec, knobs=knobs, attainable=feasible, xr_floor=xr_floor,
                         capacity_bytes_per_slot=capacity, **source))}
            row = scored[summary_key][ms].copy()
            row.update(panel_offset=panel_offset, target=target, baseline=best,
                       used_cn_ms=bridge.cn * base.radio.slot_ms,
                       baseline_cn_ms=base_bridge.cn * base.radio.slot_ms)
            for k, series in artifacts[outcome].items():
                row[k] = sum(series[lo:hi + 1])
                row[f"m10_{k}"] = sum(series[m10_start:hi + 1])
            for start_at, prefix in ((lo, ""), (m10_start, "m10_")):
                diag = attribution(reference, cutover[2], start_at, hi, t.deadline, base_cn)
                row.update({f"{prefix}{key}": value for key, value in diag.items()})
            row.update(reordering(cutover[0], cutover[1], m10_start, hi))
            row["hold_released_early"] = 0
            if arm == "S4" and bridge.hold_budget is not None:
                standard = runs.pair(replace(bridge, hold_budget=None), grid[spec])[1][2]
                row["hold_released_early"] = sum(
                    lo <= outcome[0] <= hi and outcome[3] < standard[key][3]
                    for key, outcome in cutover[2].items() if not key[0] and outcome[3] is not None
                    and standard[key][3] is not None)
            rows.append(row)
    if use_oracle:
        for ms in WINDOWS:
            window_rows = [row for row in rows if row["window_ms"] == ms]
            for branch in ("control", "cutover"):
                oracle_rows(base, trace, seed, branch, ms, window_rows)
    return rows, process_time() - start


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("fit", "tune", "test", "oracle"))
    parser.add_argument("--scope", choices=("pilot", "compact", "local", "full"), required=True)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--fit", type=Path)
    parser.add_argument("--tuning", type=Path)
    parser.add_argument("--common-only", action="store_true")
    parser.add_argument("--target", action="append", choices=TRAIN_TARGETS)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    jobs = designs(args.manifest)
    if args.stage in ("fit", "tune"):
        train = TRAIN_PILOT if args.scope == "pilot" else TRAIN
        selected = shortlist(args.fit) if args.stage == "tune" else {}
        tasks = [(job, seed, selected, args.stage, args.scope == "compact")
                 for job, seed in paired_choices(jobs, train, args.scope)]
        function = training_task
    else:
        plan = trained_choices(args.tuning, args.fit)
        if args.scope == "pilot" or args.stage == "oracle":
            cells = pilot_cells(jobs)
        else:
            cells = {"compact": compact, "local": reduced, "full": list}[args.scope](jobs)
        seeds = PILOT if args.scope == "pilot" else ((28000, 28001) if args.stage == "oracle" else TEST)
        targets = args.target or (("common",) if args.common_only or args.stage == "oracle" else TARGETS)
        tasks = [(j, seed, plan, args.stage == "oracle", targets) for j, seed in product(cells, seeds)]
        function = validation_task
    print(f"stage={args.stage} scope={args.scope} tasks={len(tasks)}", flush=True)
    save_tasks(function, tasks, args.output, args.workers)


if __name__ == "__main__":
    main()

"""Run the paired E3 screen with the M9 own-point estimator."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, replace
from functools import cache
from itertools import product
import json
from math import ceil
import os
from pathlib import Path
from resource import RUSAGE_SELF, getrusage
import sys
from time import perf_counter, process_time

sys.dont_write_bytecode = True
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(variable, "1")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))

from p3m.config import realized_xr_load, xr_load
from p3m.metrics import frame_losses, on_time
from p3m.oracle import Oracle
from p3m.sim import Episode
from runs.e3 import atomic_create, duration, edge_actions, environment, fingerprint as simulator_fingerprint, identity
from runs.e3_config import E3_TEST, E3_TRAIN, FIELDS, REGIMES, scenario_for, settings
from runs.panel import effective_spec, scheduler_panel
if __package__:
    from .ownpoint import CASES, EXACT, LEVELS, grid_targets, select_own_train, selected_names
else:
    from ownpoint import CASES, EXACT, LEVELS, grid_targets, select_own_train, selected_names

WINDOWS = (200, 100)
LOADS = (0.7, 0.9, 1.0, 1.1)
COMPETITORS = (1, 4)
WEIGHTS = (0.5, 1, 2, 4, 8)
FLOORS = ("shed_w2_min", "edf_w1_control")
G4_TAGS = ("held", "drained", "first-three-new", "other")
DEFAULT_SEEDS = 10
PILOT_SEED_START = 49000
PILOT_TRAIN_START = 48000
# No wall-clock cap (RV-M9 item 3, Claude 08/12): node and edge limits keep the oracle status deterministic across machines.
ORACLE_OPTIONS = dict(node_limit=48, max_edges=60000, time_limit=None)
SCHEMA_VERSION = 4
MISS_CAUSES = ("source-expiry", "ran-queue-or-scheduling", "solo-capacity", "path-delay")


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
    blocks = [(regime, generator, variant, parameters)
              for regime, (generator, variant, parameters) in product(REGIMES, variants())]
    g4 = {key: values[0] for key, values in settings("G4").items()}
    g4.update(g4_hold_ms=66.5, g4_q_a_cap_frames=4, g4_mu_a_fps=120)
    blocks.extend((regime, "G4", "long-hold", g4) for regime in REGIMES)
    blocks.append((REGIMES[1], "G4", "long-hold-240", {**g4, "g4_mu_a_fps": 240}))

    combinations = list(product(LOADS, COMPETITORS))
    for clock in ("arrival", "release"):
        for offset, (regime, generator, variant, parameters) in enumerate(blocks):
            # Rotate load/rivals through shards. A clock is a separate cell.
            for i in range(len(combinations)):
                load, competitors = combinations[(i + offset) % len(combinations)]
                yield dict(regime=regime, generator=generator, variant=variant, parameters=parameters,
                           load=load, competitors=competitors, clock=clock, harq=False)


def pilot_jobs(jobs):
    def select(generator, variant, load, competitors):
        return next(j for j in jobs if
                    (j["regime"], j["generator"], j["variant"], j["load"], j["competitors"], j["clock"]) ==
                    (REGIMES[1], generator, variant, load, competitors, "arrival"))
    return [
        select("G1", "max-gap", 0.7, 4),
        select("G1", "nominal", 0.7, 1),
        select("G4", "long-hold", 1.1, 4),
        select("G6", "g6_hold_ms=5", 1.1, 4),
    ]


def scenario(job):
    params = job["parameters"]
    base = scenario_for({**job, "axis": None, "magnitude": None})
    slot = base.radio.slot_ms
    updates = {}
    for key, value in params.items():
        if key not in settings(job["generator"]) or value not in settings(job["generator"])[key]:
            raise ValueError(f"Unsupported screening parameter: {key}={value}")
        if key.endswith("_ms"):
            value = ceil(value / slot - 1e-9)
        if key == "common_path_ms":
            updates.update(path_a=value, path_b=value)
        else:
            updates[FIELDS[key]] = None if value == "burst" else value
    traffic = replace(base.traffic, **updates)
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
    traffic = base.traffic
    lookback = max(traffic.deadline, traffic.hold_slots if traffic.generator == "G4" else 0)
    return traffic.cutover - lookback, traffic.cutover + round(ms / base.radio.slot_ms)


def window_units(episode, ms):
    return units_in_window(episode, window_bounds(episode.scenario, ms))


def units_in_window(episode, limits):
    lower, upper = limits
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
        "I0": ("EXP-rule-2", "PF-default"),
        "I0+C": ("LEND-RR-fixed-priority-0",),
        "I1": (f"shed-{margin}", "EDF-drop-530"),
        "I2": ("PLAN-MPC-mean-delay2",),
    }
    actions = ["pace-2x", "pace-always", "delay-path-difference", "stale"]
    if base.traffic.generator == "G2":
        actions.append("dedup")
    panel = {}
    for level, names in selected.items():
        for name, weight in product(names, WEIGHTS):
            label = f"{name}@{weight:g}"
            spec = replace(specs[f"{name}@1"], name=label, weight=weight)
            panel[label] = level, spec, "unchanged"
            if level == "I1":
                for action in actions:
                    panel[f"E/{action}/{label}"] = "E", spec, action
    return panel


def g4_frame_tags(control, cutover):
    """Tag the paired cohort by unpaced cutover ingress, in release order."""
    if cutover.scenario.traffic.generator != "G4":
        return {}
    cut = cutover.scenario.traffic.cutover
    first_drain = cut + cutover.scenario.traffic.path_a
    normal = {p.logical: p.arrival for p in control.packets if p.ue == 0}
    delayed = {p.frame: p.arrival for p in cutover.packets
               if p.ue == 0 and p.release < cut and p.arrival > normal[p.logical]}
    releases = {unit[1]: next(iter(members.values()))[0].release
                for unit, members in cutover.units.items() if unit[0] == 0}
    first_new = set(sorted((f for f, t in releases.items() if t >= cut), key=lambda f: (releases[f], f))[:3])
    return {str(f): (("held" if delayed[f] == first_drain else "drained") if f in delayed
                     else "first-three-new" if f in first_new else "other") for f in releases}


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
    if control.scenario.deadline_clock == "release" and control.frame_deadlines() != cutover.frame_deadlines():
        raise ValueError("Release-clock frame deadline mismatch")
    if control.units.keys() != cutover.units.keys():
        raise ValueError("Scored frame cohort mismatch")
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
    def first_ingress(episode):
        return {frame: min(p.arrival for copies in members.values() for p in copies if p.id not in episode.omitted)
                for (ue, frame), members in episode.units.items() if ue == 0}

    earlier = []
    if control.scenario.deadline_clock == "release" and generator in {"G1", "G6"}:
        control_ingress, cutover_ingress = map(first_ingress, (control, cutover))
        earlier = sorted(frame for frame in cutover_ingress if cutover_ingress[frame] < control_ingress[frame])
    return dict(protected_frames=sum(key[0] == 0 for key in a),
                competitor_frames=sum(key[0] != 0 for key in a), resized_frames=resized,
                earlier_protected_frames=earlier)


def score_frames(episode, result, cache):
    if cache is None:
        return [dict(ue=unit[0], frame=unit[1], release=next(iter(members.values()))[0].release,
                     met=all(any(on_time(p, result.completed) for p in copies) for copies in members.values()))
                for unit, members in episode.units.items()]
    causes = {tuple(row["unit"]): row["reason"]
              for row in frame_losses(episode, result, causes=cache)}
    frames = []
    for unit, members in episode.units.items():
        p = next(iter(members.values()))[0]
        frames.append(dict(ue=p.ue, frame=unit[1], release=p.release,
                           met=unit not in causes, cause=causes.get(unit)))
    return frames


def arm_action(action, case):
    return "unchanged" if case == "control" and action != "pace-always" else action


def evaluate_arm(episode, panel, *, control, diagnostics=True):
    warm = episode.warmup()
    caches = {"unchanged": (episode, warm, {})}
    scored = {}
    executions = {}
    case = "control" if control else "cutover"
    alternatives = dict(edge_actions(
        episode, requested={arm_action(action, case) for _, _, action in panel.values()}))
    for name, (level, spec, action) in panel.items():
        action = arm_action(action, case)
        # A zero path difference and an arrival-clock standalone stale drop
        # leave this unpaced source unchanged. Keep their labels in the panel.
        applied = action if action in alternatives else "unchanged"
        if applied not in caches:
            alternative = alternatives[applied]
            caches[applied] = (alternative, alternative.warmup(), {})
        alt, initial, causes = caches[applied]
        key = applied, effective_spec(spec, alt.scenario)
        if key not in executions:
            result = alt.run(spec, warm=initial)
            executions[key] = (score_frames(alt, result, causes if diagnostics else None), result.plan_modes)
        frames, modes = executions[key]
        scored[name] = dict(level=level, action=action, frames=frames, mpc_modes=modes)
    return scored, warm


def window_counts(policy, limits):
    lower, upper = limits
    selected = [f for f in policy["frames"] if lower <= f["release"] <= upper]
    return dict(protected_met=sum(f["met"] for f in selected if not f["ue"]),
                protected_offered=sum(not f["ue"] for f in selected),
                competitor_met=sum(f["met"] for f in selected if f["ue"]),
                competitor_offered=sum(bool(f["ue"]) for f in selected))


def frontier(episode, warm, scores, limits, targets, *, diagnostics=False):
    if not targets:
        return {}
    units = units_in_window(episode, limits)
    selected = replace(episode, units=units)
    packets, required, (p_done, c_done), rates = selected.oracle_data(warm=warm)
    s = episode.scenario
    protected = sum(unit[0] == 0 for unit in units)
    witnesses = []
    for name, counts in scores.items():
        witnesses.append((counts["protected_met"], counts["competitor_met"], name))
    done = {frame for ue, frame in units.keys() - required.keys() if ue == 0} if diagnostics else set()
    points = {}
    problem = None
    for target in sorted(targets, reverse=True):
        witness, _, witness_name = max(row for row in witnesses if row[1] >= target)
        met_frames = None
        solve_cpu = 0.0
        if witness == protected:
            bound, mode = protected, "witness-optimal"
            if diagnostics:
                met_frames = sorted(frame for ue, frame in units if ue == 0)
        else:
            if problem is None:
                problem = Oracle(packets, s.radio, episode.trace, s.t0, s.stop, frames=True,
                                 required=required, rho_override=rates)
            solve_start = process_time()
            answer = problem.solve(competitor_min=max(0, target - c_done), want_met=diagnostics, **ORACLE_OPTIONS)
            solve_cpu = process_time() - solve_start
            if answer.bound is None:
                raise ValueError(f"Infeasible oracle at {s.traffic.generator}, seed {episode.seed}, "
                                 f"window={limits}, floor {target}; scheduler witness {witness}")
            bound, mode = p_done + int(round(answer.bound)), answer.mode
            if bound < witness or bound > protected:
                raise ValueError(f"Oracle {bound} outside witness/offered [{witness}, {protected}]")
            if answer.met_units is not None:
                met_frames = sorted(done | {frame for ue, frame in answer.met_units if ue == 0})
        points[str(target)] = dict(bound=bound, witness=witness, witness_policy=witness_name,
                                   mode=mode, cpu_seconds=solve_cpu, protected_met_frames=met_frames)
    return points


def training_seeds(seed_count, pilot):
    return (tuple(range(PILOT_TRAIN_START, PILOT_TRAIN_START + seed_count)) if pilot else E3_TRAIN[:seed_count])


def select_train_panel(training, panel):
    references = {
        "shed_w2_min": next(name for name, (level, spec, _) in panel.items()
                          if level == "I1" and spec.method == "shed" and spec.weight == 2),
        "edf_w1_control": next(name for name, (level, spec, _) in panel.items()
                              if level == "I1" and spec.method == "EDF-drop" and spec.weight == 1),
    }
    selection = {}
    for ms in map(str, WINDOWS):
        totals = {case: {name: Counter() for name in panel} for case in CASES}
        for seed in training:
            for case in CASES:
                for name, counts in seed["arms"][case][ms].items():
                    totals[case][name].update(counts)
        offered = totals["control"][references[FLOORS[0]]]["competitor_offered"]
        if not offered or any(row["competitor_offered"] != offered for arm in totals.values() for row in arm.values()):
            raise ValueError("Training competitor cohort mismatch")
        def rank(name):
            return (
                totals["cutover"][name]["protected_met"], totals["control"][name]["protected_met"],
                totals["cutover"][name]["competitor_met"], name)

        selection[ms] = {}
        for floor_name, ref in references.items():
            branches = CASES if floor_name == FLOORS[0] else ("control",)
            floor = min(totals[case][ref]["competitor_met"] for case in branches)
            eligible = [name for name in panel if all(totals[case][name]["competitor_met"] >= floor for case in CASES)]
            selected = {level: max((name for name in eligible if panel[name][0] == level), key=rank, default=None)
                        for level in LEVELS}
            best = max(eligible, key=rank, default=None)
            selection[ms][floor_name] = dict(reference=ref, competitor_floor_numerator=floor,
                                             competitor_floor_denominator=offered, policies=selected,
                                             best_policy=best, best_level=panel[best][0] if best else None)
    return selection


def competitor_floor(choice, offered):
    n, d = choice["competitor_floor_numerator"], choice["competitor_floor_denominator"]
    return (n * offered + d - 1) // d


def oracle_targets(counts, choices, floors):
    """Request the common-floor and equal-met points the frozen panel can use."""
    targets = set()
    for floor_name, choice in choices.items():
        floor = floors[floor_name]
        selected = {name for name in choice["policies"].values() if name is not None}
        for name in selected:
            control, cutover = (counts[case][name]["competitor_met"] for case in CASES)
            if min(control, cutover) >= floor:
                targets.add(floor)
            if control == cutover:
                targets.add(control)
    return targets


def test_targets(counts, choices, floors, own_selection):
    floor_targets = oracle_targets(counts, choices, floors)
    names = selected_names(own_selection)
    return {case: floor_targets | {counts[case][name]["competitor_met"] for name in names} for case in CASES}


def offered_ingress(episode):
    """Count physical bytes admitted for releases in the episode's scoring interval."""
    s = episode.scenario
    offered = sum(p.size for p in episode.packets if s.score_start <= p.release < s.score_end
                  and p.id not in episode.omitted)
    budget = sum(s.radio.capacities(episode.trace[t][0], s.radio.symbols(t))[s.radio.prbs]
                 for t in range(s.score_start, s.score_end))
    return dict(bytes=offered, reference_capacity_bytes=budget, load=offered / budget if budget else None)


def one_cell(job, seeds, *, pilot):
    start, cpu = perf_counter(), process_time()
    base = scenario(job)
    panel = policy_panel(base)
    windows = {str(ms): window_bounds(base, ms) for ms in WINDOWS}
    # Pace-always can change warm-up queues. Scored frames must be released
    # after the warm-up, so the unpaced oracle starts with no scored progress
    # to reconstruct and can ignore all earlier, unscored traffic.
    if any(lower < base.t0 for lower, _ in windows.values()):
        raise ValueError("An own-point window includes frames released before warm-up ends")

    def paired(seed):
        trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
        loaded, capacity, minimum, attainable = xr_load(base, trace, job["load"])
        cutover = Episode.build(loaded, seed, trace=trace)
        control = cutover.matching_control()
        return control, cutover, capacity, minimum, attainable

    training = []
    for seed in training_seeds(len(seeds), pilot):
        seed_cpu = process_time()
        control, cutover, capacity, minimum, attainable = paired(seed)
        paired_inputs(control, cutover)
        arms = {}
        oracle = {}
        for case, ep in zip(CASES, (control, cutover), strict=True):
            scores, warm = evaluate_arm(ep, panel, control=case == "control", diagnostics=False)
            arms[case] = {ms: {name: window_counts(policy, limits) for name, policy in scores.items()}
                          for ms, limits in windows.items()}
            oracle[case] = {ms: frontier(ep, warm, counts, windows[ms], grid_targets(counts))
                            for ms, counts in arms[case].items()}
        training.append(dict(seed=seed, arms=arms, oracle=oracle, cpu_seconds=process_time() - seed_cpu,
                             reference_capacity_bytes_per_slot=capacity,
                             target_load_attainable=attainable, xr_only_load=minimum,
                             **realized_xr_load(control, capacity, job["load"])))
    selection = select_train_panel(training, panel)
    own_selection = select_own_train(training, panel)

    data = []
    for seed in seeds:
        seed_cpu = process_time()
        control, cutover, capacity, minimum, attainable = paired(seed)
        input_diff = paired_inputs(control, cutover)
        arms = {}
        tags = g4_frame_tags(control, cutover)
        floors = {ms: {key: competitor_floor(choice, sum(u[0] != 0 for u in units_in_window(control, limits)))
                       for key, choice in selection[ms].items()} for ms, limits in windows.items()}
        for case, ep in zip(CASES, (control, cutover), strict=True):
            scores, warm = evaluate_arm(ep, panel, control=case == "control")
            arms[case] = dict(policies=scores, oracle={}, warm=warm)
        for ms, limits in windows.items():
            counts = {case: {name: window_counts(policy, limits) for name, policy in arm["policies"].items()}
                      for case, arm in arms.items()}
            targets = test_targets(counts, selection[ms], floors[ms], own_selection[ms])
            for case, ep in zip(CASES, (control, cutover), strict=True):
                arm = arms[case]
                arm["oracle"][ms] = frontier(ep, arm["warm"], counts[case], limits, targets[case],
                                              diagnostics=bool(tags))
        for arm in arms.values():
            del arm["warm"]
        data.append(dict(seed=seed, input_diff=input_diff, trace_sha256=identity(control.trace),
                         target_load_attainable=attainable, xr_only_load=minimum,
                         reference_capacity_bytes_per_slot=capacity,
                         **realized_xr_load(control, capacity, job["load"]),
                         offered_ingress={"control": offered_ingress(control), "cutover": offered_ingress(cutover)},
                         cpu_seconds=process_time() - seed_cpu, competitor_floors=floors, g4_tags=tags, arms=arms))
    return dict(job=job, configuration=asdict(base),
                windows=windows, training=training, selection=selection, own_selection=own_selection,
                panel={name: dict(level=level, spec=asdict(spec), edge_action=action)
                       for name, (level, spec, action) in panel.items()},
                seeds=data, cpu_seconds=process_time() - cpu, wall_seconds=perf_counter() - start,
                peak_rss_kib=getrusage(RUSAGE_SELF).ru_maxrss)


@cache
def fingerprint():
    return identity(dict(screen=Path(__file__).read_text(), aggregator=(ROOT / "aggregate.py").read_text(),
                         own_point=(ROOT / "ownpoint.py").read_text(),
                         simulator=simulator_fingerprint(), environment=environment()))


def validate_frontier(points, counts, targets, p_offered, *, protected_ids=None):
    if set(points) != {str(target) for target in targets}:
        raise ValueError("oracle targets")
    for target, point in points.items():
        ranking = max((c["protected_met"], c["competitor_met"], name)
                      for name, c in counts.items() if c["competitor_met"] >= int(target))
        met = point["protected_met_frames"]
        if (not all(type(point[k]) is int for k in ("bound", "witness"))
                or (point["witness"], point["witness_policy"]) != (ranking[0], ranking[2])
                or not point["witness"] <= point["bound"] <= p_offered
                or point["mode"] not in (*EXACT, "LP") or not duration(point["cpu_seconds"])):
            raise ValueError("oracle results")
        if protected_ids is not None and point["mode"] in EXACT:
            if (type(met) is not list or len(met) != point["bound"]
                    or len(set(met)) != len(met) or not set(met) <= protected_ids):
                raise ValueError("oracle protected frame witness")
        elif met is not None:
            raise ValueError("unexpected oracle frame witness")


def read_checkpoint(path, design=None, signature=None):
    try:
        row = json.loads(path.read_text())
        key = row["design"]
        if not (row["schema_version"] == SCHEMA_VERSION and row["job"] == key["job"]
                and type(key["pilot"]) is bool and key["seeds"]
                and len(set(key["seeds"])) == len(key["seeds"])
                and [item["seed"] for item in row["seeds"]] == key["seeds"]
                and path.stem.endswith(identity(key)[:16])
                and (design is None or key == design)
                and (signature is None or row["fingerprint"] == signature)
                and len(row["fingerprint"]) == 64 and set(row["environment"]) == set(environment())
                and (signature is None or row["environment"] == environment())
                and duration(row["cpu_seconds"]) and duration(row["wall_seconds"])
                and type(row["peak_rss_kib"]) is int and row["peak_rss_kib"] > 0):
            raise ValueError("metadata")
        base = scenario(row["job"])
        panel = policy_panel(base)
        windows = {str(ms): list(window_bounds(base, ms)) for ms in WINDOWS}
        expected_panel = {name: dict(level=level, spec=asdict(spec), edge_action=action)
                          for name, (level, spec, action) in panel.items()}
        if (row["windows"] != windows or row["panel"] != expected_panel
                or row["configuration"] != json.loads(json.dumps(asdict(base)))):
            raise ValueError("configuration")
        train = row["training"]
        if ([r["seed"] for r in train] != list(training_seeds(len(key["seeds"]), key["pilot"]))
                or set(key["seeds"]) & {r["seed"] for r in train}):
            raise ValueError("training seeds")
        for seed in train:
            if (set(seed["arms"]) != set(CASES) or set(seed["oracle"]) != set(CASES)
                    or not duration(seed["cpu_seconds"])):
                raise ValueError("training arms")
            validate_load(seed)
            for case, arm in seed["arms"].items():
                if (set(arm) != set(windows) or set(seed["oracle"][case]) != set(windows)
                        or any(set(policies) != set(panel) for policies in arm.values())):
                    raise ValueError("training policy panel")
                for ms, policies in arm.items():
                    for counts in policies.values():
                        if (not all(type(counts[k]) is int and counts[k] >= 0
                                    for k in ("protected_met", "protected_offered", "competitor_met", "competitor_offered"))
                                or any(counts[f"{group}_met"] > counts[f"{group}_offered"]
                                       for group in ("protected", "competitor"))):
                            raise ValueError("training counts")
                    p_offered = {counts["protected_offered"] for counts in policies.values()}
                    c_offered = {counts["competitor_offered"] for counts in policies.values()}
                    if len(p_offered) != 1 or len(c_offered) != 1:
                        raise ValueError("training cohort")
                    validate_frontier(seed["oracle"][case][ms], policies, grid_targets(policies), p_offered.pop())
        if row["selection"] != select_train_panel(train, panel):
            raise ValueError("training selection")
        if row["own_selection"] != select_own_train(train, panel):
            raise ValueError("own-point training selection")
        for seed in row["seeds"]:
            validate_load(seed)
            if (not duration(seed["cpu_seconds"]) or len(seed["trace_sha256"]) != 64
                    or set(seed["arms"]) != set(CASES) or set(seed["offered_ingress"]) != set(CASES)):
                raise ValueError("seed diagnostics")
            for load in seed["offered_ingress"].values():
                amount, capacity = load["bytes"], load["reference_capacity_bytes"]
                if not duration(amount) or not duration(capacity) or load["load"] != (amount / capacity if capacity else None):
                    raise ValueError("realized arm load")
            offered = seed["input_diff"]
            if not all(type(offered[name]) is int and offered[name] >= 0
                       for name in ("protected_frames", "competitor_frames")):
                raise ValueError("offered frame counts")
            if not isinstance(offered["resized_frames"], list):
                raise ValueError("input diff")
            earlier = offered["earlier_protected_frames"]
            if (not isinstance(earlier, list) or not all(type(frame) is int for frame in earlier)
                    or earlier != sorted(set(earlier))
                    or (earlier and (base.deadline_clock != "release" or base.traffic.generator not in {"G1", "G6"}))):
                raise ValueError("earlier protected ingress")
            cohort = None
            if set(seed["competitor_floors"]) != set(windows):
                raise ValueError("test floor panel")
            counts = {}
            for case, arm in seed["arms"].items():
                counts[case] = {ms: {} for ms in windows}
                if set(arm["policies"]) != set(panel) or set(arm["oracle"]) != set(windows):
                    raise ValueError("policy or oracle panel")
                for name, policy in arm["policies"].items():
                    level, _, action = panel[name]
                    if (policy["level"] != level or policy["action"] != arm_action(action, case)
                            or not isinstance(policy["mpc_modes"], dict)
                            or not isinstance(policy["frames"], list) or not policy["frames"]):
                        raise ValueError("policy results")
                    frames = {}
                    for frame in policy["frames"]:
                        unit = frame["ue"], frame["frame"]
                        if (not all(type(k) is int and k >= 0 for k in (*unit, frame["release"]))
                                or unit in frames or type(frame["met"]) is not bool
                                or (frame["cause"] is not None if frame["met"] else frame["cause"] not in MISS_CAUSES)):
                            raise ValueError("frame results")
                        frames[unit] = frame["release"]
                    if cohort is None:
                        cohort = frames
                    if frames != cohort:
                        raise ValueError("incomplete frame cohort")
                    for ms, limits in windows.items():
                        counts[case][ms][name] = window_counts(policy, limits)
            tags = seed["g4_tags"]
            if any((0, frame) not in cohort for frame in earlier):
                raise ValueError("earlier protected ingress outside cohort")
            valid_ids = {str(frame) for ue, frame in cohort if ue == 0} if base.traffic.generator == "G4" else set()
            if set(tags) != valid_ids or not set(tags.values()) <= set(G4_TAGS):
                raise ValueError("G4 frame tags")
            for ms, (lower, upper) in windows.items():
                per_arm = {case: counts[case][ms] for case in CASES}
                p_ids = {frame for (ue, frame), release in cohort.items() if ue == 0 and lower <= release <= upper}
                rival_offered = sum(ue != 0 and lower <= release <= upper for (ue, _), release in cohort.items())
                expected = {key: competitor_floor(choice, rival_offered) for key, choice in row["selection"][ms].items()}
                if seed["competitor_floors"][ms] != expected:
                    raise ValueError("test floor")
                targets = test_targets(per_arm, row["selection"][ms], expected, row["own_selection"][ms])
                for case, arm in seed["arms"].items():
                    validate_frontier(arm["oracle"][ms], per_arm[case], targets[case], len(p_ids),
                                      protected_ids=p_ids if tags else None)
    except (KeyError, TypeError, ValueError, AttributeError, OverflowError) as error:
        raise ValueError(f"Incomplete or incompatible screen checkpoint: {path} ({error})") from error
    return row


def validate_load(seed):
    if (type(seed["target_load_attainable"]) is not bool or type(seed["realized_xr_over_nominal"]) is not bool
            or not all(duration(seed[name]) for name in ("reference_capacity_bytes_per_slot",
                        "pre_cutover_source_bytes", "pre_cutover_xr_bytes"))
            or not all(seed[name] is None or duration(seed[name]) for name in ("xr_only_load",
                        "realized_pre_cutover_load", "realized_pre_cutover_xr_load"))):
        raise ValueError("realized seed load")


def cell_task(job, seeds, pilot, out, signature):
    key = dict(job=job, seeds=list(seeds), pilot=pilot)
    path = out / f"{job['regime']}_{job['generator']}_{identity(key)[:16]}.json"
    if not path.exists():
        record = one_cell(job, seeds, pilot=pilot)
        if atomic_create(path, dict(**record, design=key, fingerprint=signature,
                                    schema_version=SCHEMA_VERSION, environment=environment())):
            return path.name, record["cpu_seconds"], "complete"
    old = read_checkpoint(path, key, signature)
    return path.name, old["cpu_seconds"], "resume"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("manifest", "pilot-manifest", "pilot", "run"))
    parser.add_argument("--out", type=Path)
    parser.add_argument("--seeds", type=int, default=DEFAULT_SEEDS, choices=(5, 6, 10))
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--shard", type=int, default=0)
    args = parser.parse_args()
    if args.workers < 1 or not 0 <= args.shard < args.shards:
        parser.error("invalid worker or shard count")
    design = list(manifest())
    pilot = args.mode in {"pilot", "pilot-manifest"}
    if pilot:
        design = pilot_jobs(design)
    seeds = tuple(range(PILOT_SEED_START, PILOT_SEED_START + args.seeds)) if pilot else E3_TEST[:args.seeds]
    jobs = design[args.shard::args.shards]
    if args.mode in {"manifest", "pilot-manifest"}:
        for job in jobs:
            print(json.dumps(dict(job=job, seeds=seeds, pilot=pilot), sort_keys=True))
        return

    out = args.out or ROOT / ("pilot_m10" if pilot else "production_m10") / "raw"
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

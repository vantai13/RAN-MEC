"""Matched E3 cells with train-only selection and atomic scenario checkpoints."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, replace
from hashlib import sha256
import json
from math import ceil, isfinite
import os
from pathlib import Path
import platform
import sys
from tempfile import NamedTemporaryFile
from time import perf_counter, process_time

import numpy as np
import scipy
import yaml

from p3m.config import ROOT, WORKSPACE, realized_xr_load, xr_load
from p3m.frontier import evaluate
from p3m.mechanisms import mechanism_config
from p3m.metrics import bootstrap, frame_losses, score
from p3m.oracle import HIGHS_THREADS
from p3m.policies import RR
from p3m.sim import Episode
from runs.e3_config import E3_TEST, E3_TRAIN, PILOT_SEEDS, REGIMES, cells, scenario_for, settings
from runs.panel import FLOORS, WEIGHTS, effective_spec, scheduler_panel

LEVELS = ("I0", "I0+C", "I1", "I2", "E")
EXACT = ("MILP", "witness-optimal")
SCHEMA_VERSION = 1


def ratios(rows):
    totals = [sum(x[k] for x in rows) for k in
              ("protected_met", "protected_offered", "competitor_met", "competitor_offered")]
    p, po, c, co = totals
    return (p / po if po else None, c / co if co else None, p, po, c, co)


def picks(panel):
    """Freeze a frontier per level/family/weight using training observations."""
    choices = {}
    for name, rows in panel.items():
        p, c, pm, po, cm, co = ratios(rows)
        choices[name] = (p or 0, c or 0, (pm + cm) / max(1, po + co))
    return choices


def best(choices, names, floor=None):
    if floor is None:
        return max(names, key=lambda name: (choices[name][2], choices[name][1], choices[name][0], name),
                   default=None)
    eligible = [name for name in names if choices[name][1] + 1e-12 >= floor]
    return max(eligible, key=lambda name: (choices[name][0], choices[name][1], choices[name][2], name),
               default=None)


def edge_actions(episode, requested=None):
    s, t = episode.scenario, episode.scenario.traffic
    yield "unchanged", episode
    bytes_per_packet = t.packet_max
    packets_per_slot = t.frame_mean * t.fps * s.radio.slot_ms / (1000 * bytes_per_packet)
    deadlines = episode.frame_deadlines()
    if requested is not None and "pace-always" in requested:
        cap = max(1, ceil(2 * packets_per_slot))
        yield "pace-always", Episode.build(replace(s, traffic=replace(t, pace=cap, pace_always=True)),
                                           episode.seed, trace=episode.trace, frame_deadlines=deadlines)
    if t.generator == "none":
        return
    for scale in (1, 2, 4):
        if requested is not None and f"pace-{scale}x" not in requested:
            continue
        cap = max(1, ceil(scale * packets_per_slot))
        yield f"pace-{scale}x", Episode.build(replace(s, traffic=replace(t, pace=cap)), episode.seed,
                                               trace=episode.trace, frame_deadlines=deadlines)
    delay = max(0, t.path_a - t.path_b)
    if delay and (requested is None or "delay-path-difference" in requested):
        yield "delay-path-difference", Episode.build(replace(s, traffic=replace(t, pace_delay=delay)),
                                                     episode.seed, trace=episode.trace, frame_deadlines=deadlines)
    if t.generator == "G2" and (requested is None or "dedup" in requested):
        yield "dedup", Episode.build(replace(s, traffic=replace(t, suppress_duplicates=True)),
                                     episode.seed, trace=episode.trace, frame_deadlines=deadlines)
    if s.deadline_clock == "release" and (requested is None or "stale" in requested):
        yield "stale", Episode.build(replace(s, traffic=replace(t, stale_edge=True)),
                                     episode.seed, trace=episode.trace, frame_deadlines=deadlines)


def append_panel(record, episode, arms):
    warm = record["warm"]
    cache = {}
    for family, spec in arms:
        key = effective_spec(spec, episode.scenario)
        if key not in cache:
            cache[key] = score(episode, episode.run(spec, warm=warm))
        record["by_policy"][spec.name] = dict(family=family, policy=spec.name, level=spec.level,
                                             weight=spec.weight, **cache[key])


def append_edge(record, episode, candidates, specs):
    alternatives = [(action, alternative, record["warm"] if action == "unchanged" else alternative.warmup())
                    for action, alternative in edge_actions(episode)]
    for base in candidates:
        _, spec = specs[base]
        for action, alternative, warm in alternatives:
            name = f"E/{action}/{base}"
            if action == "unchanged":
                row = record["by_policy"][base].copy()
            else:
                # Removing physical copies shifts later packet IDs, including
                # those of rival packets already present during warm-up.
                output = alternative.run(spec, warm=warm)
                row = score(alternative, output)
            row.update(family="E/" + action, policy=name, level="E", weight=spec.weight,
                       edge_base=base, action=action)
            record["by_policy"][name] = row


def index_records(records):
    output = defaultdict(list)
    for record in records:
        for name, row in record["by_policy"].items():
            output[name].append(row)
    return output


def eligible_for(row, level):
    if row["level"] == level:
        return True
    return row["level"] in {"I0+C": ("I0",), "I1": ("I0",), "I2": ("I0", "I1"),
                           "E": ()}.get(level, ())


def choose(records):
    panel = index_records(records)
    choices = picks(panel)
    return {
        level: {str(floor): best(choices, [n for n, rows in panel.items() if eligible_for(rows[0], level)], floor / 100)
                for floor in FLOORS}
        for level in LEVELS
    }, {
        " / ".join((level, family, str(weight))): best(choices, names)
        for (level, family, weight), names in group(panel).items()
    }


def group(panel):
    grouped = defaultdict(list)
    for name, (row, *_) in panel.items():
        grouped[row["level"], row["family"], row["weight"]].append(name)
    return grouped


def allowed_suffixes(selection):
    primary, family = selection
    return set(family.values()) | {name for floor in primary.values() for name in floor.values() if name}


def summarize(cases, selections):
    train_positions = selections
    test = {case: [r for r in records if r["split"] == "test"] for case, records in cases.items()}
    policy_frontiers, headroom = {}, {}
    for case, records in test.items():
        panel = index_records(records)
        policy_frontiers[case] = []
        for key, name in train_positions[case][1].items():
            rows = panel[name]
            p, c, pm, po, cm, co = ratios(rows)
            policy_frontiers[case].append(dict(label=key, level=rows[0]["level"], policy=name,
                                               protected=p, competitor=c, p_met=pm, p_offered=po,
                                               c_met=cm, c_offered=co,
                                               p_ci=bootstrap([(r["protected_met"], r["protected_offered"]) for r in rows]),
                                               c_ci=bootstrap([(r["competitor_met"], r["competitor_offered"]) for r in rows])))
        for row in policy_frontiers[case]:
            row["pareto"] = not any(
                other["level"] == row["level"] and other["protected"] is not None and other["competitor"] is not None
                and row["protected"] is not None and row["competitor"] is not None
                and other["protected"] >= row["protected"] and other["competitor"] >= row["competitor"]
                and (other["protected"] > row["protected"] or other["competitor"] > row["competitor"])
                for other in policy_frontiers[case])
    for level in LEVELS:
        headroom[level] = {}
        for floor in FLOORS:
            key = str(floor)
            names = {case: train_positions[case][0][level][key] for case in test}
            floor_pairs, equal_pairs, exact_modes = 0, [], Counter()

            def gap(record, row, target):
                point = record["oracle"][target]
                if point["protected_bound"] is None:
                    return None
                observed = max(r["protected_met"] for r in record["by_policy"].values()
                               if r["competitor_met"] >= target)
                offered = row["protected_offered"]
                base = row["protected_met"]
                return dict(upper=(point["protected_bound"] - base) / offered,
                            witness=(observed - base) / offered, mode=point["mode"],
                            competitor_met=row["competitor_met"], competitor_offered=row["competitor_offered"])

            for cut, ctrl in zip(test["cutover"], test["control"], strict=True):
                assert cut["seed"] == ctrl["seed"]
                if None in names.values():
                    break
                cut_row = cut["by_policy"][names["cutover"]]
                ctrl_row = ctrl["by_policy"][names["control"]]
                records = (cut, ctrl)
                rows = (cut_row, ctrl_row)
                targets = [(r["competitor_offered"] * floor + 99) // 100 for r in rows]
                if any(r["competitor_met"] < target or not r["protected_offered"]
                       for r, target in zip(rows, targets, strict=True)):
                    continue
                floor_pairs += 1
                if (cut_row["competitor_offered"] and ctrl_row["competitor_offered"] and
                    cut_row["competitor_offered"] == ctrl_row["competitor_offered"] and
                    cut_row["competitor_met"] == ctrl_row["competitor_met"]):
                    arms = [gap(rec, row, row["competitor_met"]) for rec, row in zip(records, rows, strict=True)]
                    if None in arms:
                        continue
                    equal_pairs.append(dict(seed=cut["seed"], cutover=arms[0], control=arms[1]))
                    exact_modes.update(arm["mode"] for arm in arms)

            def mean(pairs, metric):
                return 100 * sum(metric(x["cutover"], x["control"]) for x in pairs) / len(pairs) if pairs else None

            exact = bool(equal_pairs) and all(mode in EXACT for mode in exact_modes)
            complete = len(equal_pairs) == len(test["cutover"])
            headroom[level][key] = dict(
                policies=names, test_pairs=len(test["cutover"]), floor_pairs=floor_pairs,
                equal_competitor_pairs=len(equal_pairs), unmatched_pairs=len(test["cutover"]) - len(equal_pairs),
                oracle_modes=dict(exact_modes),
                model_oracle_mode="MILP/witness" if exact else "bound only" if equal_pairs else "unavailable",
                model_oracle_cutover_specific_pp=mean(equal_pairs, lambda a, b: a["upper"] - b["upper"])
                if exact and complete else None,
                equal_share_partial_difference_pp=mean(equal_pairs, lambda a, b: a["upper"] - b["upper"])
                if exact and not complete else None,
                equal_share_physical_interval_pp=[
                    mean(equal_pairs, lambda a, b: a["witness"] - b["upper"]),
                    mean(equal_pairs, lambda a, b: a["upper"] - b["witness"]),
                ] if equal_pairs else None,
                exact_pairs=equal_pairs)
    return policy_frontiers, headroom


def one_cell(job, pilot=False):
    started, cpu = perf_counter(), process_time()
    base = scenario_for(job)
    cases = {"cutover": [], "control": []}
    seeds = (PILOT_SEEDS[:1], PILOT_SEEDS[1:]) if pilot else (E3_TRAIN, E3_TEST)
    arms = scheduler_panel(base, nr=True)
    specs = {spec.name: (family, spec) for family, spec in arms}
    for split, cohort in zip(("train", "test"), seeds, strict=True):
        for seed in cohort:
            trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
            scenario, capacity, minimum, attainable = xr_load(base, trace, job["load"])
            cutover = Episode.build(scenario, seed, trace=trace)
            control = cutover.matching_control()
            realized = realized_xr_load(control, capacity, job["load"])
            for case, ep in (("cutover", cutover), ("control", control)):
                record = dict(seed=seed, split=split, by_policy={}, warm=ep.warmup(), episode=ep,
                              reference_capacity_bytes_per_slot=capacity, xr_only_load=minimum,
                              target_load_attainable=attainable, **realized)
                append_panel(record, ep, arms)
                cases[case].append(record)
    selections = {}
    for case, records in cases.items():
        train = [r for r in records if r["split"] == "train"]
        summary = index_records(train)
        choices = picks(summary)
        edge_baselines = {best(choices, [n for n, rows in summary.items()
                                         if eligible_for(rows[0], level) and rows[0]["weight"] == weight])
                          for level in ("I0", "I1") for weight in WEIGHTS}
        for record in train:
            append_edge(record, record["episode"], sorted(edge_baselines), specs)
        selections[case] = choose(train)
        for record in records:
            ep = record.pop("episode")
            if record["split"] == "test":
                append_edge(record, ep, sorted(edge_baselines), specs)
            warm = record.pop("warm")
            oracle, rho = evaluate(ep, list(record["by_policy"].values()), incumbent=RR, warm=warm)
            record["oracle"] = oracle
            if record["split"] == "test":
                record["frame_losses"] = {}
                alternatives = {action: (alt, warm if action == "unchanged" else alt.warmup())
                                for action, alt in edge_actions(ep)}
                loss_causes = defaultdict(dict)
                for name in sorted(allowed_suffixes(selections[case])):
                    row = record["by_policy"][name]
                    if row["level"] == "E":
                        spec = specs[row["edge_base"]][1]
                        action = row["action"]
                        alt, edge_warm = alternatives[action]
                        output = alt.run(spec, warm=edge_warm)
                        record["frame_losses"][name] = frame_losses(alt, output, rho, loss_causes[action])
                    else:
                        spec = specs[name][1]
                        record["frame_losses"][name] = frame_losses(ep, ep.run(spec, warm=warm), rho, loss_causes["unchanged"])
    frontiers, headroom = summarize(cases, selections)
    return dict(job=job, regime_configuration=asdict(base), train_seeds=seeds[0], test_seeds=seeds[1],
                pilot=pilot, cases=cases, frozen_training_choices=selections,
                oracle_capacity_model="harq-optimistic-continuous-prb" if job["harq"] else "continuous-prb",
                frontiers=frontiers, headroom=headroom,
                headroom_without_comparisons={level: sum(row["equal_competitor_pairs"] == 0
                                                        for row in floors.values())
                                              for level, floors in headroom.items()},
                cpu_seconds=process_time() - cpu,
                wall_seconds=perf_counter() - started)


def identity(data):
    return sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def fingerprint():
    paths = sorted((ROOT / "p3m").glob("*.py"))
    paths += [ROOT / "runs" / filename for filename in ("e3.py", "e3_config.py", "panel.py")]
    paths += [WORKSPACE / "M2_params/params.yaml"]
    return identity([sha256(path.read_bytes()).hexdigest() for path in paths] + [mechanism_config()[1]])


def environment():
    names = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS")
    return dict(python=sys.version, numpy=np.__version__, scipy=scipy.__version__, pyyaml=yaml.__version__,
                system=platform.system(), machine=platform.machine(), libc=list(platform.libc_ver()),
                threads={**{name: os.environ.get(name) for name in names}, "highs": HIGHS_THREADS})


def duration(value):
    return type(value) in (int, float) and isfinite(value) and value >= 0


def read_e3_checkpoint(path, job, signature, pilot):
    try:
        row = json.loads(path.read_text())
        train, test = (PILOT_SEEDS[:1], PILOT_SEEDS[1:]) if pilot else (E3_TRAIN, E3_TEST)
        if not (row["schema_version"] == SCHEMA_VERSION and row["fingerprint"] == signature
                and row["environment"] == environment() and row["job"] == job and row["pilot"] is pilot
                and row["m4_sha256"] == mechanism_config()[1] and row["mechanism_config"]
                and row["regime_configuration"] and row["oracle_capacity_model"]
                and row["train_seeds"] == list(train) and row["test_seeds"] == list(test)
                and duration(row["cpu_seconds"]) and duration(row["wall_seconds"])):
            raise ValueError("metadata")
        for case in ("control", "cutover"):
            episodes = row["cases"][case]
            if [(ep["seed"], ep["split"]) for ep in episodes] != [
                    *((s, "train") for s in train), *((s, "test") for s in test)]:
                raise ValueError("seed panel")
            for ep in episodes:
                if not (ep["by_policy"] and ep["oracle"] and "realized_pre_cutover_load" in ep
                        and type(ep["realized_xr_over_nominal"]) is bool
                        and (ep["split"] == "train" or ep["frame_losses"])):
                    raise ValueError("episode results")
                for policy in ep["by_policy"].values():
                    for name in ("protected", "competitor", "cell"):
                        if not 0 <= policy[name + "_met"] <= policy[name + "_offered"]:
                            raise ValueError("policy counts")
                    point = ep["oracle"][str(policy["competitor_met"])]
                    if not policy["protected_met"] <= point["protected_bound"] <= policy["protected_offered"]:
                        raise ValueError("oracle result")
                    if point["mode"] not in (*EXACT, "LP"):
                        raise ValueError("oracle mode")
            if not row["frontiers"][case] or len(row["frozen_training_choices"][case]) != 2:
                raise ValueError("frontier results")
        for level in LEVELS:
            floors = row["headroom"][level]
            if set(floors) != {str(floor) for floor in FLOORS} or not all(
                    gap["equal_competitor_pairs"] + gap["unmatched_pairs"] == len(test)
                    and "model_oracle_cutover_specific_pp" in gap for gap in floors.values()):
                raise ValueError("headroom results")
            if row["headroom_without_comparisons"][level] != sum(
                    gap["equal_competitor_pairs"] == 0 for gap in floors.values()):
                raise ValueError("headroom coverage")
    except (KeyError, TypeError, ValueError, AttributeError, OverflowError) as error:
        raise ValueError(f"Incomplete or incompatible E3 checkpoint: {path} ({error})") from error
    return row


def atomic_create(path, data):
    """Publish a complete result once, even with concurrent invocations."""
    with NamedTemporaryFile("w", dir=path.parent, prefix=path.stem + ".", suffix=".tmp", delete=False) as out:
        temporary = Path(out.name)
        try:
            json.dump(data, out, allow_nan=False, separators=(",", ":"))
            out.write("\n")
            out.flush()
            os.fsync(out.fileno())
            try:
                os.link(temporary, path)
            except FileExistsError:
                return False
            return True
        finally:
            temporary.unlink()


def task(args):
    job, folder, signature, pilot = args
    path = folder / f"{job['regime']}_{job['generator']}_{identity(job)[:16]}.json"
    if path.is_file():
        old = read_e3_checkpoint(path, job, signature, pilot)
        return path.name, old["cpu_seconds"], "resume"
    output = one_cell(job, pilot)
    output.update(schema_version=SCHEMA_VERSION, fingerprint=signature, environment=environment(),
                  mechanism_config=mechanism_config()[0], m4_sha256=mechanism_config()[1])
    if atomic_create(path, output):
        return path.name, output["cpu_seconds"], "complete"
    old = read_e3_checkpoint(path, job, signature, pilot)
    return path.name, old["cpu_seconds"], "resume"


def pilot_jobs():
    design = list(cells())
    predicates = (
        lambda x: x["regime"] == REGIMES[0] and x["generator"] == "G1" and x["variant"] == "nominal"
        and x["competitors"] == 1 and x["load"] == .5 and x["clock"] == "release" and not x["harq"],
        lambda x: x["regime"] == REGIMES[1] and x["generator"] == "G5" and x["axis"] == "g5_intra_ratio"
        and x["magnitude"] == max(settings("G5")["g5_intra_ratio"]) and x["competitors"] == 4
        and x["load"] == 1.2 and x["clock"] == "arrival" and not x["harq"],
        lambda x: x["regime"] == REGIMES[2] and x["generator"] == "G2"
        and x["axis"] == "g2_overlap_ms" and x["magnitude"] == max(settings("G2")["g2_overlap_ms"])
        and x["competitors"] == 4 and x["load"] == 1.2 and x["clock"] == "release" and not x["harq"],
        lambda x: x["regime"] == REGIMES[1] and x["generator"] == "G6" and x["harq"] and x["clock"] == "arrival",
    )
    return [next(x for x in design if predicate(x)) for predicate in predicates]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("run", "pilot", "manifest"))
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "e3")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--shard", type=int, default=0)
    args = parser.parse_args()
    if not (0 <= args.shard < args.shards and args.workers >= 1):
        parser.error("invalid shard or worker count")
    all_jobs = pilot_jobs() if args.mode == "pilot" else list(cells())
    jobs = [job for i, job in enumerate(all_jobs) if i % args.shards == args.shard]
    if args.mode == "manifest":
        for job in jobs:
            print(json.dumps(job))
        return
    args.out.mkdir(parents=True, exist_ok=True)
    signature = fingerprint()
    items = ((job, args.out, signature, args.mode == "pilot") for job in jobs)
    if args.workers == 1:
        for i, result in enumerate(map(task, items), 1):
            print(i, len(jobs), *result, flush=True)
    else:
        # Bound queued input on Python 3.14. Each worker checkpoints its own
        # scenario, so progress survives even when another scenario fails.
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for i, result in enumerate(pool.map(task, items, buffersize=2 * args.workers), 1):
                print(i, len(jobs), *result, flush=True)


if __name__ == "__main__":
    main()

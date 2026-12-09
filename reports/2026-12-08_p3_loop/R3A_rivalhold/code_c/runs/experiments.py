"""E1 artifact factorial, E2 LTE sweep and E3 cloud runner."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
from dataclasses import asdict, replace
from itertools import product
from math import log1p
import json
from pathlib import Path
import sys
from time import perf_counter

from p3m.config import E3_SEEDS, LOADS, OLD_RATES, OLD_STARTS, ROOT, TEST_SEEDS, TRAIN_SEEDS
from p3m.config import e3_values, old_scenario, pf_defaults, xr_load, xr_scenario
from p3m.frontier import evaluate
from p3m.metrics import aggregate
from p3m.metrics import score as score_episode
from p3m.oracle import solve
from p3m.policies import RR, STOCK, Spec
from p3m.sim import Episode
from runs.e3 import choose, summarize as matched_summary
from runs.panel import effective_spec, scheduler_panel


def artifact_policies(artifact):
    partial, aware = artifact
    base = Spec("RR", "RR", partial, aware, spare_protected=partial and not aware)
    return [base, *(replace(base, name=f"LEND-fixed-{t}", loan="fixed", start=t)
                    for t in OLD_STARTS),
            replace(base, name="LEND-receiver", loan="receiver", start=336),
            replace(base, name="LEND-expiry", loan="expiry", start=336)]


def main_policies(cutover, slot_ms):
    alpha, default_ms, _ = pf_defaults(slot_ms)
    smec_window = -slot_ms / log1p(-0.01)
    specs = [RR, Spec("MW", "MW"), Spec("EDF", "EDF"),
             Spec("SMEC", "SMEC", pf_alpha=2, pf_ms=smec_window)]
    specs.extend(Spec(f"PF-{label}", "PF", pf_ms=ms, pf_alpha=alpha)
                 for label, ms in (("default", default_ms), ("500", 500), ("1000", 1000)))
    specs.extend(Spec(f"EDF-drop-{margin}", "EDF-drop", drop_margin=margin)
                 for margin in (0, 530, 1060))
    for h, r in ((8, 4), (12, 4), (16, 8)):
        specs.append(Spec(f"PLAN-MPC-{h}-{r}", "MPC", horizon=round(h / slot_ms), period=round(r / slot_ms)))
        specs.append(replace(specs[-1], name=f"PLAN-MPC-no-plan-{h}-{r}", uses_plan=False))
    for method in ("RR", "PF"):
        for offset in (-4, 0, 4):
            start = cutover + round(offset / slot_ms)
            specs.append(Spec(f"LEND-{method}-fixed-{offset:+d}", method, loan="fixed", start=start,
                              pf_ms=default_ms, pf_alpha=alpha))
        for mode, groups in product(("receiver", "expiry"), (1, 2, 3)):
            specs.append(Spec(f"LEND-{method}-{mode}-{groups}", method, loan=mode, groups=groups,
                              pf_ms=default_ms, pf_alpha=alpha))
    return specs


def cells(experiment):
    if experiment == "E1":
        for rate, background, seed in product(OLD_RATES, ("stable", "burst"), TEST_SEEDS):
            yield dict(experiment=experiment, rate=rate, background=background, seed=seed, split="test")
    elif experiment == "E2":
        for load, (split, seeds) in product(LOADS, (("train", TRAIN_SEEDS), ("test", TEST_SEEDS))):
            for seed in seeds:
                yield dict(experiment=experiment, load=load, seed=seed, split=split)
    elif experiment == "E3":
        for environment, gen, comp, load, seed in product(
                ("umi", "uma"), ("G1", "G2", "G3", "G4"), range(1, 5), LOADS, E3_SEEDS):
            yield dict(experiment=experiment, environment=environment, gen=gen, comp=comp,
                       load=load, seed=seed, split="test")


def prepare(job):
    name = job["experiment"]
    if name == "E1":
        scenario = old_scenario(job["rate"], job["background"])
        arms = [(f"tail={int(a)}_fit={int(b)}", policy)
                for a, b in product((False, True), repeat=2) for policy in artifact_policies((a, b))]
        return scenario, STOCK, arms
    if name == "E2":
        scenario = old_scenario(load=job["load"])
    else:
        scenario = xr_scenario(job["gen"], job["comp"], environment=job["environment"])
    return scenario, RR, scheduler_panel(scenario)


def run_episode(job):
    scenario, incumbent, arms = prepare(job)
    load_meta = {}
    trace = None
    if job["experiment"] == "E3":
        trace = scenario.channel.build(scenario.stop, scenario.traffic.competitors + 1,
                                       scenario.radio.max_mcs, job["seed"] + 102039)
        scenario, capacity, minimum, attainable = xr_load(scenario, trace, job["load"])
        load_meta = dict(reference_capacity_bytes_per_slot=capacity, xr_only_load=minimum,
                         target_load_attainable=attainable)
    episode = Episode.build(scenario, job["seed"], trace=trace)
    rows = []
    for case in ("cutover", "control"):
        if case == "control":
            traffic = replace(scenario.traffic, generator="none")
            episode = Episode.build(replace(scenario, traffic=traffic), job["seed"], trace=episode.trace)
        warm = episode.warmup(incumbent)
        batch, cache = [], {}
        for family, policy in arms:
            key = effective_spec(policy, episode.scenario)
            if key not in cache:
                result = episode.run(policy, incumbent=incumbent, warm=warm)
                cache[key] = score_episode(episode, result)
            metrics = cache[key]
            batch.append(dict(job, **load_meta, policy=policy.name, level=policy.level, artifact=family if job["experiment"] == "E1" else "standard",
                              settings=asdict(policy), case=case, family=family, weight=policy.weight, **metrics))
        points, _ = evaluate(episode, batch, incumbent=incumbent, warm=warm)
        for row in batch:
            row["oracle_frontier"] = points
        rows.extend(batch)
    return rows


def group_name(policy):
    if policy.startswith("LEND-"):
        return policy.rsplit("-", 1)[0].rstrip("-+")
    if policy.startswith("PLAN-MPC-no-plan"):
        return "PLAN-MPC-no-plan"
    if policy.startswith("PLAN-MPC"):
        return "PLAN-MPC"
    if policy.startswith(("PF-", "EDF-drop-")):
        return policy.rsplit("-", 1)[0]
    return policy


def pick(rows):
    return max(rows, key=lambda r: (r["cell_ci"][0], r["competitor_ci"][0] or 0,
                                    r["protected_ci"][0], r["policy"]))


def summarize(rows, name, folder):
    if name == "E2" and {r["split"] for r in rows} == {"train", "test"}:
        matched = []
        by_load = defaultdict(lambda: defaultdict(dict))
        for row in rows:
            records = by_load[row["load"]][row["case"]]
            rec = records.setdefault(row["seed"], dict(seed=row["seed"], split=row["split"], by_policy={},
                                                      oracle=row["oracle_frontier"]))
            rec["by_policy"][row["policy"]] = row
        for load, data in by_load.items():
            cases = {k: list(v.values()) for k, v in data.items()}
            selection = {k: choose([r for r in items if r["split"] == "train"]) for k, items in cases.items()}
            frontiers, gaps = matched_summary(cases, selection)
            matched.append(dict(load=load, frozen_choices=selection, frontier=frontiers, headroom=gaps))
        write_json(folder / "E2_matched.json", matched)
    rows = [row for row in rows if row["case"] == "cutover"]
    axes = {"E1": ["rate", "background", "artifact"], "E2": ["load"],
            "E3": ["environment", "gen", "comp", "load"]}[name]
    summary = aggregate(rows, [*axes, "split", "policy", "level", "family"])
    write_json(folder / f"{name}_summary.json", summary)
    flat = [{**{k: v for k, v in row.items() if not k.endswith("_ci")},
             **{f"{k[:-3]}_{field}": value for k, ci in row.items() if k.endswith("_ci")
                for field, value in zip(("share", "lo", "hi"), ci, strict=True)}}
            for row in summary]
    write_csv(folder / f"{name}_summary.csv", flat)
    frontiers, headroom, tuned_policy_rows, ablations = [], [], [], []
    grouped = defaultdict(list)
    for row in summary:
        grouped[tuple(row[k] for k in axes)].append(row)
    for key, records in grouped.items():
        test = [r for r in records if r["split"] == "test"]
        if not test:
            continue
        for point in test:
            px, py = point["competitor_ci"][0] or 0, point["protected_ci"][0]
            dominated = any(
                (qx := other["competitor_ci"][0] or 0) >= px
                and (qy := other["protected_ci"][0]) >= py and (qx > px or qy > py)
                for other in test)
            frontiers.append({**dict(zip(axes, key, strict=True)), "policy": point["policy"],
                              "protected": py, "competitor": point["competitor_ci"][0],
                              "pareto": not dominated})
        if name == "E1":
            continue
        tuned = defaultdict(list)
        for row in records:
            if row["split"] == "train":
                tuned[row["family"]].append(row)
        if tuned:
            finalists = defaultdict(list)
            for variants in tuned.values():
                selected = pick(variants)
                finalists[selected["level"]].append(selected)
            i0 = pick(finalists["I0"])
            i1 = pick([i0, *finalists["I1"]])
            i2 = pick([i1, *finalists["I2"]])
            lookup = {r["policy"]: r for r in test}
            for family, variants in tuned.items():
                selected = pick(variants)
                row = lookup[selected["policy"]]
                tuned_policy_rows.append({**row, "train_variants": len(variants)})
            levels = [lookup[r["policy"]] for r in (i0, i1, i2)]
        else:
            i0 = pick([r for r in test if r["level"] == "I0"])
            i1 = pick([i0, *(r for r in test if r["level"] == "I1")])
            i2 = pick([i1, *(r for r in test if r["level"] == "I2")])
            levels = [i0, i1, i2]
        entries = [r["cell_ci"][0] for r in levels]
        oracle = levels[-1]["oracle_ci"][0]
        i1 = levels[1]
        episode_i1 = [r for r in rows if r["split"] == "test" and r["policy"] == i1["policy"]
                      and tuple(r[k] for k in axes) == key]
        p_cap = sum(r["oracle_protected_at_own_competitor"] for r in episode_i1)
        headroom.append(dict(zip(axes, key, strict=True), policies=[r["policy"] for r in levels],
                             protected=[r["protected_ci"][0] for r in levels],
                             competitor=[r["competitor_ci"][0] for r in levels],
                             cell=entries, oracle=oracle, oracle_count=i1["oracle_met"],
                             cell_offered=i1["cell_offered"],
                             delta=[entries[1] - entries[0], entries[2] - entries[1], oracle - entries[2]],
                             protective_bound_at_i1_competitor_floor=(
                                 p_cap / i1["protected_offered"] if i1["protected_offered"] else None),
                             competitor_met_floor=i1["competitor_met"],
                             competitor_offered=i1["competitor_offered"]))

        lookup = {r["policy"]: r for r in test}
        for planned in [r for r in test if r["level"] == "I2"]:
            without = lookup.get(planned["policy"].replace("PLAN-MPC-", "PLAN-MPC-no-plan-", 1))
            if without is None:
                continue
            ablations.append(dict(zip(axes, key, strict=True), policy=planned["policy"],
                                  protected_with=planned["protected_met"],
                                  protected_without=without["protected_met"],
                                  protected_offered=planned["protected_offered"],
                                  competitor_with=planned["competitor_met"],
                                  competitor_without=without["competitor_met"],
                                  competitor_offered=planned["competitor_offered"],
                                  cell_with=planned["cell_met"], cell_without=without["cell_met"],
                                  cell_offered=planned["cell_offered"]))

    write_csv(folder / f"{name}_frontier.csv", frontiers)
    write_csv(folder / f"{name}_announcement.csv", ablations)
    if tuned_policy_rows:
        write_json(folder / f"{name}_tuned.json", tuned_policy_rows)
        write_csv(folder / f"{name}_tuned.csv", tuned_policy_rows)
    if headroom:
        write_json(folder / f"{name}_headroom.json", headroom)
    return summary


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + "\n")


def write_csv(path, rows):
    if rows:
        with path.open("w") as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def execute(experiment, workers, folder, *, limit=None, shard=0, shards=1):
    if workers < 1 or shards < 1 or not 0 <= shard < shards:
        raise ValueError("Invalid worker or shard configuration")
    folder.mkdir(parents=True, exist_ok=True)
    jobs = [job for i, job in enumerate(cells(experiment)) if i % shards == shard]
    if limit is not None:
        jobs = jobs[:limit]
    path = folder / f"{experiment}_episodes.jsonl"
    tick = perf_counter()
    rows = []
    # Preserve any successful batches on disk if a later worker fails.
    with path.open("w", buffering=1) as file, ProcessPoolExecutor(max_workers=workers) as pool:
        for i, batch in enumerate(pool.map(run_episode, jobs), 1):
            for row in batch:
                file.write(json.dumps(row, allow_nan=False) + "\n")
            rows.extend(batch)
            if i % 10 == 0 or i == len(jobs):
                print(f"{experiment} {i}/{len(jobs)} scenarios, {len(rows)} policy episodes",
                      file=sys.stderr, flush=True)
    return finish(experiment, rows, jobs, folder, workers, shard, shards, tick)


def finish(experiment, rows, jobs, folder, workers, shard, shards, tick, simulation_elapsed=None):
    summary = summarize(rows, experiment, folder)
    write_csv(folder / f"{experiment}_episodes.csv", rows)
    milp_cases = {(r["seed"], r["case"], r.get("load"), r.get("rate"), r.get("background"))
                  for r in rows if r["oracle_mode"] == "MILP"}
    audit = dict(experiment=experiment, scenarios=len(jobs), policy_episodes=len(rows),
                 checks=sum(r["capacity_checks"] for r in rows), summary_rows=len(summary),
                 oracle_violations=sum(r["oracle_violation"] for r in rows),
                 oracle_milp_cases=len(milp_cases), elapsed_seconds=perf_counter() - tick,
                 workers=workers, shard=shard, shards=shards)
    if simulation_elapsed is not None:
        audit["aggregation_seconds"] = audit["elapsed_seconds"]
        audit["elapsed_seconds"] += simulation_elapsed
        audit["simulation_seconds_from_file_times"] = simulation_elapsed
    if experiment == "E2":
        alpha, window, source = pf_defaults(1)
        audit["pf"] = dict(exponent=alpha, efold_ms=window, source=source)
    write_json(folder / f"{experiment}_audit.json", audit)
    return audit


def summarize_existing(experiment, folder, workers, simulation_elapsed):
    """Resume aggregation from a completed, unmodified raw JSONL run."""
    if simulation_elapsed is None or simulation_elapsed < 0:
        raise ValueError("Resume requires the original simulation runtime from the log or file times")
    start = perf_counter()
    jobs = list(cells(experiment))
    job_fields = list(jobs[0])
    index = {tuple(job[k] for k in job_fields): job for job in jobs}
    expected = {}
    for key, job in index.items():
        _, _, arms = prepare(job)
        expected[key] = {(case, family, spec.name) for case in ("cutover", "control") for family, spec in arms}
    actual = defaultdict(set)
    settings, oracles, rows = {}, {}, []
    raw = folder / f"{experiment}_episodes.jsonl"
    with raw.open() as source:
        for line in source:
            row = json.loads(line)
            key = tuple(row[k] for k in job_fields)
            arm = row["case"], row["family"], row["policy"]
            if key not in expected or arm not in expected[key] or arm in actual[key]:
                raise ValueError(f"Unexpected or duplicate raw row: {key}, {arm}")
            actual[key].add(arm)
            # All rows in the same case share the same oracle frontier.
            oracle_key = key, row["case"]
            if oracle_key not in oracles:
                oracles[oracle_key] = {int(k): value for k, value in row["oracle_frontier"].items()}
            row["oracle_frontier"] = oracles[oracle_key]
            row["settings"] = settings.setdefault((row["artifact"], row["policy"]), row["settings"])
            rows.append(row)
    if actual != expected:
        raise ValueError("Raw JSONL does not contain the complete expected design")
    return finish(experiment, rows, jobs, folder, workers, 0, 1, start, simulation_elapsed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", choices=("E1", "E2"))
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--folder", type=Path, default=ROOT / "results")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument("--summarize-existing", action="store_true")
    parser.add_argument("--simulation-elapsed", type=float)
    args = parser.parse_args()
    if args.summarize_existing:
        print(summarize_existing(args.experiment, args.folder, args.workers, args.simulation_elapsed))
    else:
        print(execute(args.experiment, args.workers, args.folder, limit=args.limit,
                      shard=args.shard, shards=args.shards))


if __name__ == "__main__":
    main()

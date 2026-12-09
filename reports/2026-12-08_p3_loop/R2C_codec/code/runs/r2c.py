"""Run the R2C pilot, trained premise, and capacity estimator reformulations."""
import argparse
import csv
import json
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, replace
from itertools import chain, product
from pathlib import Path
from statistics import mean
from time import perf_counter, process_time

from p3m.codec import (
    Arm, BASE_BREAK_MS, FOOTER_FRAMES, change_span, context, link_map, score, simulate, slots,
)
from p3m.config import m2_entries, xr_load
from runs.e3_config import REGIMES, scenario_for

LOADS = (0.7, 0.9, 1.0)
RIVALS = (1, 4)
RATES = (60, 90)
RATIOS = (2, 4, 6)
GOPS = (30, 60, 0)
RTTS = (10, 30, 60)
WINDOWS = (100, 200)
WEIGHTS = (0.5, 1.0, 2.0, 4.0, 8.0)
TRAIN = tuple(range(18000, 18010))
TEST = tuple(range(28000, 28010))
MARKS = ("guard", "timer")
# One rival-count index per profile/load, chosen for factor-level coverage.
CORE_RIVALS = ((0, 1, 1), (1, 0, 1), (1, 0, 1))
BASELINES = (Arm("B0"), Arm("B3"),
             *(Arm(f"B1-k{k}", period=k) for k in (2, 3, 4, 6, 8, 12)),
             *(Arm(f"B2-k{k}", period=k) for k in (2, 3, 4, 5, 6, 8)))
REFRESH_GRID = ((0.65, 3, 4), (0.8, 3, 6), (1.0, 3, 8),
                (0.65, 5, 8), (0.8, 5, 4), (1.0, 5, 6))
FUTURE = tuple(Arm(f"OR-eta{eta:g}", eta=eta, limit=8, estimate="future")
               for eta in (0.65, 0.85, 1.0))
METHODS = tuple(Arm(f"M1-{est}-{k}", eta=eta, delta_ms=delta, limit=limit, estimate=est)
                for est in ("mean", "p25", "granted")
                for k, (eta, delta, limit) in enumerate(REFRESH_GRID))
FAMILIES = ("B0", "B1", "B2", "B3")


@dataclass(frozen=True)
class Cell:
    regime: str
    load: float
    rivals: int
    fps: int
    ratio: int
    gop: int
    rtt: int

    @property
    def key(self):
        return "/".join(str(value) for value in asdict(self).values())


def physical_grid(design):
    for i, j, l, m in product(range(3), range(3), range(2), range(2)):
        base = REGIMES[i], LOADS[j], RIVALS[l], RATES[m]
        if design in ("method-local", "method-core"):
            if m != (i + j + l) % 2 or (design == "method-core" and l != CORE_RIVALS[i][j]):
                continue
            # Two RF conditions for each profile/load, sampled from the
            # previously declared nominal and rotating premise layers.
            codec = (((4, 60, 30) if l == 0 else (RATIOS[(i + j + l + m) % 3],
                      GOPS[(i + 2 * j + m) % 3], RTTS[(2 * i + j + l) % 3])),)
        elif design == "local":
            # Two slices per RF cell, one nominal and one rotating codec
            # setting. Selection is fixed before observing any outcomes.
            codec = dict.fromkeys(((4, 60, 30),
                                   (RATIOS[(i + j + l + m) % 3],
                                    GOPS[(i + 2 * j + m) % 3],
                                    RTTS[(2 * i + j + l) % 3])))
        else:
            codec = product(RATIOS, GOPS, RTTS)
        yield from (Cell(*base, *setting) for setting in codec)


def configuration(cell, seed):
    source = scenario_for(dict(regime=cell.regime, generator="G3", competitors=cell.rivals,
                               axis=None, magnitude=None, clock="release", harq=False))
    profile = m2_entries()["regimes"][cell.regime]["value"]
    traffic = replace(source.traffic, fps=cell.fps, catchup_fps=120,
                      frame_mean=round(profile["protected"]["bitrate_mbps"] * 1e6 / (8 * cell.fps)),
                      rival_frame_mean=round(profile["rival"]["bitrate_mbps"] * 1e6 / (8 * cell.fps)))
    source = replace(source, traffic=traffic)
    anchor = traffic.cutover
    end = anchor + change_span(source) + slots(max(WINDOWS), source) + 1
    source_end = end + traffic.frame_jitter + 1
    traffic = replace(traffic, offered_stop=source_end, competitor_stop=source_end)
    stop = source_end + max(traffic.path_a, traffic.path_b, traffic.competitor_path)
    stop += max(traffic.deadline, traffic.rival_deadline) + traffic.frame_jitter + 1
    s = replace(source, traffic=traffic, score_start=anchor - slots(50, source),
                score_end=end, stop=stop)
    trace = s.channel.build(s.stop, cell.rivals + 1, s.radio.max_mcs, seed + 102039)
    s, solo, _, attainable = xr_load(s, trace, cell.load)
    return context(s, seed, trace, attainable and solo > 0, solo)


def marked(arms):
    return tuple(replace(arm, name=f"{'M2' + arm.name[2:] if arm.family == 'M1' else arm.name}+{psi}",
                         psi=psi) for arm in arms for psi in MARKS)


def family(arm):
    return arm.name.split("+")[0].split("-")[0]


def candidates(stage):
    if stage == "weight":
        return (Arm("B0"),)
    if stage == "premise-train":
        return BASELINES
    if stage == "method-train":
        return (*marked(BASELINES), *METHODS, *marked(METHODS))
    if stage == "pilot":
        return (*BASELINES, *FUTURE, *marked(BASELINES), *METHODS, *marked(METHODS))
    raise ValueError(stage)


def upper_bound(ctx, window):
    """Relax contention/dependencies and minimize the offered per-frame bytes."""
    s, traffic = ctx.scenario, ctx.scenario.traffic
    links = link_map(s, ctx.releases, slots(BASE_BREAK_MS, s))
    lo = traffic.cutover - slots(50, s)
    hi = traffic.cutover + ctx.observation_span + slots(window, s)
    minimum = traffic.frame_mean * 3 // 4
    possible = 0
    for i, release in enumerate(ctx.releases):
        if not lo <= release <= hi:
            continue
        if release < traffic.cutover:
            arrival = release + traffic.path_a
        else:
            # B3 may offer a different catch-up ordering. Relax to immediate
            # arrival after its own earliest ready instant or G3's arrival.
            b3_fastest = max(release, traffic.cutover + ctx.max_break) + traffic.path_b
            common = links[i].arrival
            arrival = min(b3_fastest, common if common is not None else b3_fastest)
        possible += sum(ctx.solo[arrival:release + traffic.deadline]) >= minimum
    return possible


def launch_one(task):
    cell, seed, requested, winners, reuse = task
    cpu0 = process_time()
    t0 = perf_counter()
    ctx = configuration(cell, seed)
    results = {}
    for arm, weight, control in requested:
        signature = arm, weight, control
        if signature not in results:
            results[signature] = simulate(ctx, arm, cell.ratio, cell.gop, cell.rtt, weight, control=control)
    rows = []
    for w in WINDOWS:
        choices = winners.get(str(w))
        arm_scores = {}
        common = dict(cell=cell.key, **asdict(cell), window=w, seed=seed, attainable=int(ctx.attainable),
                      solo_before=ctx.solo_before,
                      observation_ms=ctx.observation_span * ctx.scenario.radio.slot_ms + w)
        upper = upper_bound(ctx, w)
        for (arm, weight, control), (encoder, result) in results.items():
            if choices is not None and (arm, weight, control) not in choices:
                continue
            summary = score(ctx, encoder, result, w)
            if arm.family == "OR":
                name = arm.name
            elif control:
                name = "CTL"
            elif choices is None and len(requested) == len(WEIGHTS) and arm.name == "B0":
                name = f"B0@{weight:g}"
            else:
                name = arm.name
            row = dict(**common, arm=name, configuration=arm.name, weight=weight, **summary,
                       oracle_upper=upper)
            if summary["usable"] > upper and not control:
                raise AssertionError((cell.key, seed, w, name, summary["usable"], upper))
            rows.append(row)
            arm_scores[name] = row
        if choices is not None:
            # A feasible hindsight menu including the baseline and method
            # actions, plus future-driven variations. Keep the witness and
            # a genuinely optimistic, independent outer bound.
            menu = [r for n, r in arm_scores.items() if n != "CTL"] + reuse.get(str(w), [])
            best = max(menu, key=lambda r: (r["usable"], r["rival_met"], r["be_delivered"], r["arm"]))
            rows.append(dict(best, arm="OR", configuration=best["arm"]))
            assert all(r["usable"] <= best["usable"] for r in menu)
    timing = dict(cell=cell.key, seed=seed, runs=len(results), wall_s=perf_counter() - t0,
                  cpu_s=process_time() - cpu0, attainable=int(ctx.attainable))
    return rows, timing


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def csv_writer(destination, row):
    writer = csv.DictWriter(destination, fieldnames=tuple(row))
    writer.writeheader()
    return writer


def selected_train(path):
    groups = {}
    for row in read_csv(path):
        if row["attainable"] != "1":
            continue
        key = row["cell"], row["window"]
        groups.setdefault(key, {}).setdefault(row["arm"], []).append(row)
    lookup = {arm.name: arm for arm in (*BASELINES, *marked(BASELINES), *METHODS, *marked(METHODS))}
    selected = {}
    for key, panel in groups.items():
        def quality(name):
            rows = panel[name]
            rival_rate = sum(int(r["rival_met"]) for r in rows) / sum(int(r["rival_n"]) for r in rows)
            return (round(mean(int(r["usable"]) for r in rows), 10), rival_rate,
                    mean(int(r["be_delivered"]) for r in rows),
                    -mean(int(r["state_bytes"]) for r in rows),
                    -mean(int(r["protected_bytes"]) for r in rows))

        selected[key] = {}
        for group in (*FAMILIES, "B0+PSI", "B1+PSI", "B2+PSI", "B3+PSI",
                      *(f"M{i}-{est}" for i in (1, 2) for est in ("mean", "p25", "granted"))):
            members = [n for n in panel if (
                (n.startswith(group + "-") or n == group) and "+" not in n
                if group in FAMILIES
                else family(lookup[n]) == group[:2] and "+" in n if group.endswith("+PSI")
                else n.startswith(group + "-"))]
            if not members:
                continue
            pick = max(members, key=lambda n: (quality(n), n))
            selected[key][group] = lookup[pick]
        for suffix in ("", "+PSI"):
            eligible = [selected[key][f"B{i}{suffix}"].name for i in (1, 2, 3)
                        if f"B{i}{suffix}" in selected[key]]
            if eligible:
                pick = max(eligible, key=lambda n: (quality(n), n))
                selected[key][f"incumbent{suffix}"] = lookup[pick]
    return selected


def weight_panel(path):
    rows = [r for r in read_csv(path) if r["attainable"] == "1" and r["window"] == "200"]
    groups = {}
    for row in rows:
        key = row["regime"], float(row["load"]), int(row["rivals"]), int(row["fps"])
        groups.setdefault(key, {}).setdefault(float(row["weight"]), []).append(row)
    output = {}
    for key, panel in groups.items():
        def perf(weight):
            items = panel[weight]
            rivals = sum(int(x["rival_met"]) for x in items) / sum(int(x["rival_n"]) for x in items)
            return mean(int(x["usable"]) for x in items), rivals
        rival_floor = perf(1.0)[1] - 0.01
        output[key] = max((w for w in panel if perf(w)[1] >= rival_floor),
                          key=lambda w: (*perf(w), -abs(w - 1.0), -w))
    return output


def lookup_weight(cell, panel):
    return panel.get((cell.regime, cell.load, cell.rivals, cell.fps), 1.0)


def tasks(args):
    grid = list(physical_grid(args.design))
    if args.part is not None:
        ix, total = args.part
        grid = grid[ix::total]
    if args.stage == "pilot":
        dense = Cell(REGIMES[1], 1.0, 4, 90, 6, 30, 60)
        tdd = Cell(REGIMES[2], 1.0, 4, 90, 6, 30, 60)
        pilot = [(a, 1.0, False) for a in candidates("pilot")]
        pilot.append((Arm("B1-k4", period=4), 1.0, True))
        for i, cell in enumerate((dense, tdd)):
            yield cell, 38000 + i, pilot, {str(w): pilot for w in WINDOWS}, {}
        return
    weights = weight_panel(args.weight_file) if args.weight_file else {}
    if args.stage == "weight":
        for cell in grid:
            if (cell.ratio, cell.gop, cell.rtt) == (4, 60, 30):
                for seed in TRAIN:
                    yield cell, seed, [(Arm("B0"), w, False) for w in WEIGHTS], {}, {}
        return
    if args.stage.endswith("-train"):
        for cell, seed in product(grid, TRAIN):
            yield cell, seed, [(arm, lookup_weight(cell, weights), False)
                              for arm in candidates(args.stage)], {}, {}
        return

    premise = selected_train(args.premise_train)
    method = selected_train(args.method_train) if args.method_train else {}
    reused = {}
    if args.premise_test:
        for row in read_csv(args.premise_test):
            if row["arm"] not in ("CTL", "OR"):
                integer = ("usable", "rival_met", "be_delivered")
                for field in integer:
                    row[field] = int(row[field])
                reused.setdefault((row["cell"], int(row["seed"]), row["window"]), []).append(row)
    for cell, seed in product(grid, TEST):
        requested, winners, reuse = set(), {}, {}
        wgt = lookup_weight(cell, weights)
        for w in map(str, WINDOWS):
            key = cell.key, w
            if key not in premise:
                # No attainable training seed. Retain a declared fallback
                # to expose separately whatever test load this cell reaches.
                b = {"B0": Arm("B0"), "B1": Arm("B1-k6", period=6),
                     "B2": Arm("B2-k4", period=4), "B3": Arm("B3")}
                b["incumbent"] = b["B1"]
            else:
                b = premise[key]
            if args.stage == "premise-test":
                chosen = [(arm, wgt, False) for arm in (*[b[g] for g in FAMILIES], *FUTURE)]
                chosen.append((b["incumbent"], wgt, True))
            else:
                m = method.get(key, {})
                arms = [arm for g, arm in m.items() if not g.startswith("incumbent")]
                existing = {arm.name for arm in arms}
                for arm in tuple(arms):
                    if arm.family == "M2":
                        twin = arm.name.split("+")[0].replace("M2-", "M1-", 1)
                        if twin not in existing:
                            existing.add(twin)
                            arms.append(replace(arm, name=f"{twin}~pair", psi="off"))
                chosen = [(arm, wgt, False) for arm in arms]
                reuse[w] = reused.get((cell.key, seed, w), [])
                if not chosen:
                    chosen = [(arm, wgt, False) for arm in (METHODS[0], marked(METHODS[:1])[0])]
            winners[w] = chosen
            requested.update(chosen)
        yield cell, seed, sorted(requested, key=lambda x: (x[0].name, x[1], x[2])), winners, reuse



def attach_prefix(args, work):
    """Reuse only complete pre-failure premise-train blocks from the v2 design."""
    if not args.resume_raw:
        return [], work
    if args.stage != "premise-train" or args.resume_timing is None:
        raise ValueError("Resume expects premise-train and both raw and timing CSVs")
    timing = {(r["cell"], int(r["seed"])): r for r in read_csv(args.resume_timing)}
    raw = defaultdict(list)
    for row in read_csv(args.resume_raw):
        raw[row["cell"], int(row["seed"])].append(row)
    done, pending = [], []
    for task in work:
        cell, seed, requested, _, _ = task
        key = cell.key, seed
        expected = {(str(w), a.name) for a, _, _ in requested for w in WINDOWS}
        rows = raw.get(key, ())
        if key not in timing or len(rows) != len(expected) or {
            (row["window"], row["arm"]) for row in rows
        } != expected:
            pending.append(task)
            continue
        profile = m2_entries()["regimes"][cell.regime]["value"]["protected"]
        frame_mean = round(profile["bitrate_mbps"] * 1e6 / (8 * cell.fps))
        for row in rows:
            if "observation_ms" not in row or row["rate_error_bytes"] != "0":
                raise ValueError(f"Incompatible prefix at {key}")
            row["footer_bytes"] = (int(row["footer_bytes"])
                                   + (FOOTER_FRAMES - int(row["footer_frames"])) * frame_mean)
            row["footer_frames"] = FOOTER_FRAMES
            for field in ("pre_n", "pre_met", "pre_usable"):
                row.setdefault(field, "")
        old = timing[key]
        done.append((rows, dict(old, runs=int(old["runs"]), cpu_s=float(old["cpu_s"]))))
    return done, pending

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=("pilot", "weight", "premise-train", "premise-test", "method-train", "method-test"))
    p.add_argument("--design", choices=("local", "method-local", "method-core", "full"), default="local")
    p.add_argument("--part", nargs=2, type=int, metavar=("INDEX", "COUNT"))
    p.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    p.add_argument("--weight-file", type=Path)
    p.add_argument("--premise-train", type=Path)
    p.add_argument("--method-train", type=Path)
    p.add_argument("--premise-test", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--resume-raw", type=Path)
    p.add_argument("--resume-timing", type=Path)
    args = p.parse_args()
    if args.part and not 0 <= args.part[0] < args.part[1]:
        p.error("--part needs 0 <= INDEX < COUNT")
    if args.stage.endswith("-test") and not args.premise_train:
        p.error("test stages need --premise-train")
    if args.stage == "method-test" and not (args.method_train and args.premise_test):
        p.error("method-test needs --method-train and --premise-test")
    work = list(tasks(args))
    reused, pending = attach_prefix(args, work)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    scratch = args.out.with_suffix(".partial.csv")
    times = args.out.with_suffix(".timing.csv")
    t0 = perf_counter()
    cpu = runs = 0
    reused_cpu = sum(timing["cpu_s"] for _, timing in reused)
    print(f"{args.stage}: planned {len(work)}, reused {len(reused)} validated cell-seeds", flush=True)
    with scratch.open("x", newline="") as raw, times.open("x", newline="") as log:
        if args.workers > 1:
            executor = ProcessPoolExecutor(args.workers)
            result = executor.map(launch_one, pending)
        else:
            executor = None
            result = map(launch_one, pending)
        data_writer = time_writer = None
        try:
            for n, (rows, timing) in enumerate(chain(reused, result), 1):
                if data_writer is None:
                    data_writer = csv_writer(raw, rows[0])
                    time_writer = csv_writer(log, timing)
                data_writer.writerows(rows)
                time_writer.writerow(timing)
                raw.flush()
                log.flush()
                cpu += timing["cpu_s"]
                runs += timing["runs"]
                if n % 25 == 0 or n == len(work):
                    print(f"{args.stage}: {n}/{len(work)} cell-seeds, {runs} episodes, CPU {cpu:.2f}s",
                          flush=True)
        finally:
            if executor:
                executor.shutdown()
    if args.out.exists():
        raise FileExistsError(args.out)
    scratch.rename(args.out)
    print(json.dumps(dict(stage=args.stage, cell_seeds=len(work), episodes=runs, cpu_s=cpu,
                          wall_s=perf_counter() - t0, workers=args.workers,
                          reused_groups=len(reused), reused_cpu_s=reused_cpu), sort_keys=True))


if __name__ == "__main__":
    main()

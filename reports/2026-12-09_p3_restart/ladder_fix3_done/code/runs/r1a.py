"""R1A upstream screen, paired slot experiments and per-seed oracle."""
import argparse
import csv
from bisect import bisect_left, bisect_right
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, replace
from itertools import chain
from pathlib import Path
from random import Random
from statistics import mean
from time import perf_counter, process_time

from runs.r1a_config import Cell, full_grid, local_grid, mechanism_grid, pilot_cells, scenario
from p3m.config import realized_xr_load, xr_load
from p3m.metrics import on_time
from p3m.migration import GRIDS, MigrationPlan, StateMigration, decide, plan_at, slots, timeline
from p3m.policies import Spec
from p3m.sim import Episode
from p3m.traffic import index_arrivals, protected_deliveries, protected_source, xr_frame_batches

TRAIN = tuple(range(18000, 18010))
TEST = tuple(range(28000, 28010))
WINDOWS = (100, 200)
WEIGHTS = (0.5, 1, 2, 4, 8)


def group_frames(packets):
    groups = defaultdict(list)
    for p in packets:
        if p.frame is not None:
            groups[p.ue, p.frame].append(p)
    return sorted(groups.values(), key=lambda members: members[0].release)


def prefix(values):
    out = [0]
    for n in values:
        out.append(out[-1] + n)
    return out


class SeedRun:
    def __init__(self, cell, base, seed, engine):
        self.seed = seed
        self.engine = engine
        self.slot = base.radio.slot_ms
        self.cell = cell
        self.trigger = base.traffic.cutover
        self.cache = {}
        self.warm = None
        self.slot_runs = 0
        self.control = None
        if engine == "slot":
            radio = base.radio
            trace = base.channel.build(base.stop, cell.rivals + 1, radio.max_mcs, seed + 102039)
            loaded, capacity, minimum, attained = xr_load(base, trace, cell.load)
            self.control = Episode.build(replace(loaded, traffic=replace(loaded.traffic, generator="none")),
                                         seed, trace=trace)
            self.realized = realized_xr_load(self.control, capacity, cell.load)["realized_pre_cutover_load"]
            self.attained = attained
            self.base = loaded
            self.pack_groups = group_frames(p for p in self.control.packets if p.ue == 0)
            self.rivals = group_frames(p for p in self.control.packets if p.ue != 0)
            self.rival_releases = [p[0].release for p in self.rivals]
            self.other = tuple(p for p in self.control.packets if p.ue != 0)
            self.be_ids = {p.id for p in self.other if p.deadline is None}
            self.warm = self.control.warmup(log=True)
        else:
            self.attained = self.realized = None
            self.base = base

        self.traffic = self.base.traffic
        # protected_source is the canonical M10 source, including random phase, jitter and sizes.
        sizes = defaultdict(int)
        releases = {}
        for t, size, frame in protected_source(self.traffic, self.slot, Random(seed)):
            sizes[frame] += size
            releases[frame] = t
        self.source = [(releases[f], value, f) for f, value in sizes.items()]
        self.releases = [t for t, _, _ in self.source]
        past = bisect_left(self.releases, self.trigger)
        self.last_release = self.releases[past - 1]
        radio = self.base.radio
        peak = max(radio.capacities(radio.max_mcs, radio.symbols(t))[radio.prbs]
                   for t in range(len(radio.tdd)))
        self.air = tuple((size + peak - 1) // peak for size in sizes.values())
        if self.control is None:
            rival = replace(self.traffic, frame_mean=self.traffic.rival_frame_mean,
                            frame_sd=self.traffic.rival_frame_sd)
            offers = sorted((t, sum(pdus))
                            for ue in range(1, self.cell.rivals+1)
                            for t, pdus in xr_frame_batches(rival, self.traffic.competitor_stop,
                                                          self.slot, Random(seed + 5303 * ue)))
            self.rival_releases = [t for t, _ in offers]
            path = 0 if self.base.deadline_clock == "arrival" else self.traffic.competitor_path
            self.rival_met = prefix(path + (size+peak-1)//peak <= rival.rival_deadline
                                    for _, size in offers)
        self.minimum_air = (self.traffic.frame_mean + peak - 1) // peak
        self.nominal_ingress = tuple(t + self.traffic.path_a for t in self.releases)
        if self.control is not None:
            assert [(p[0].release, sum(q.size for q in p), p[0].frame) for p in self.pack_groups] == self.source
        self.penalty = slots(cell.penalty, self.slot)
        self.model = StateMigration(cell.mb, cell.dynamic, cell.mb * cell.dynamic * cell.update_hz,
                                   cell.gb_s, cell.overhead,
                                   {"uniform": 0, "burst": 2, "wide": 4, "narrow": 1}[cell.dirty])
        self.horizon = slots(cell.limit, self.slot)
        self.copy = timeline(self.model, self.trigger, self.trigger + self.horizon,
                             self.releases, self.slot, cell.fps)

    def plan(self, policy, params):
        return decide(policy, params, self.model, self.copy, self.traffic, self.slot,
                      self.penalty, self.minimum_air, self.last_release)

    def ingress(self, plan):
        return tuple(at for _, _, at, _, _ in
                     protected_deliveries(replace(self.traffic, migration=plan), self.source, self.slot))

    def solo_met(self, ingress):
        arrival_clock = self.base.deadline_clock == "arrival"
        return prefix(at is not None and air + (0 if arrival_clock else at - release) <= self.traffic.deadline
                      for release, at, air in zip(self.releases, ingress, self.air, strict=True))

    def outcome(self, ingress, weight):
        key = ingress, weight
        if key in self.cache:
            return self.cache[key]
        if self.engine == "upstream":
            result = self.solo_met(ingress), self.rival_met, None
        else:
            episode = self.control
            if ingress != self.nominal_ingress:
                packets, omitted = [], set()
                for group, at in zip(self.pack_groups, ingress, strict=True):
                    if at is None:
                        omitted.update(p.id for p in group)
                        packets.extend(group)
                    else:
                        delta = at - group[0].arrival if self.base.deadline_clock == "arrival" else 0
                        packets.extend(replace(p, arrival=at, deadline=p.deadline + delta) for p in group)
                # EDF-drop depends on arrivals and packet deadlines. All score IDs,
                # traffic, and the no-gate configuration remain shared.
                packets = tuple(chain(packets, self.other))
                episode = replace(self.control, packets=packets, omitted=frozenset(omitted),
                                  arrivals=index_arrivals(packets, omitted))
            policy = Spec("EDF-drop-530", "EDF-drop", drop_margin=530, weight=weight)
            run = episode.run(policy, warm=self.warm, log=True)
            self.slot_runs += 1
            deadlines = episode.frame_deadlines() if self.base.deadline_clock == "arrival" else None
            met = [all((run.completed.get(p.id, float("inf")) <= deadlines[0, p.frame])
                       if deadlines is not None else on_time(p, run.completed) for p in group)
                   for group in self.pack_groups]
            competitors = prefix(all(on_time(p, run.completed) for p in group) for group in self.rivals)
            be = None
            if self.be_ids:
                per_slot = [0] * self.base.stop
                for t, event, packet_id, amount in run.events:
                    if event == "serve" and packet_id in self.be_ids:
                        per_slot[t] += amount
                be = prefix(per_slot)
            result = prefix(met), competitors, be
        self.cache[key] = result
        return result

    def measure(self, plan, outcomes, control, window):
        met, rivals, be = outcomes
        ctrl, ctrl_rival, ctrl_be = control
        cut = plan.commit
        offset = slots(window, self.slot)
        i = bisect_left(self.releases, cut)
        j = bisect_right(self.releases, cut + offset)
        k = bisect_left(self.releases, self.trigger)
        z = bisect_right(self.releases, self.trigger + offset)
        complete = bisect_right(self.releases, self.trigger + self.horizon + offset)
        if rivals is None:
            cmet = cm_control = c_offered = fixed_cmet = fixed_cctrl = fixed_coffered = None
        else:
            a = bisect_left(self.rival_releases, cut)
            b = bisect_right(self.rival_releases, cut + offset)
            cmet, cm_control, c_offered = rivals[b] - rivals[a], ctrl_rival[b] - ctrl_rival[a], b - a
            fixed_a = bisect_left(self.rival_releases, self.trigger)
            fixed_b = bisect_right(self.rival_releases, self.trigger + offset)
            fixed_cmet = rivals[fixed_b] - rivals[fixed_a]
            fixed_cctrl = ctrl_rival[fixed_b] - ctrl_rival[fixed_a]
            fixed_coffered = fixed_b - fixed_a
        cm, m = ctrl[j] - ctrl[i], met[j] - met[i]
        return dict(control=cm, met=m, offered=j-i, loss=cm-m, loss_pp=100*(cm-m)/(j-i),
                    prewait_loss=ctrl[i]-ctrl[k]-met[i]+met[k],
                    trigger_loss=ctrl[z]-ctrl[k]-met[z]+met[k],
                    full_trigger_loss=ctrl[complete]-ctrl[k]-met[complete]+met[k],
                    full_trigger_offered=complete-k,
                    competitor_met=cmet, competitor_control=cm_control, competitor_offered=c_offered,
                    fixed_competitor_met=fixed_cmet, fixed_competitor_control=fixed_cctrl,
                    fixed_competitor_offered=fixed_coffered,
                    competitor_be_bytes=(be[cut+offset+1]-be[cut]) if be is not None else None,
                    competitor_be_control_bytes=(ctrl_be[cut+offset+1]-ctrl_be[cut]) if be is not None else None,
                    commit_slot=cut, wait_ms=(cut-self.trigger)*self.slot, break_ms=plan.downtime*self.slot,
                    overlap_ms=plan.overlap*self.slot,
                    realized_load=self.realized, target_attainable=self.attained)

    def evaluate(self, plan, weights, ingress=None):
        if ingress is None:
            ingress = self.ingress(plan)
        return {w: self.measure(plan, self.outcome(ingress, weights[w]),
                                self.outcome(self.nominal_ingress, weights[w]), w) for w in WINDOWS}

    def oracle(self, weights, candidates, *, trigger_best=None):
        best, extended = {}, {}
        def key(row):
            return (row["loss"], row["prewait_loss"], row["trigger_loss"], row["wait_ms"])
        def add(output, plan, ingress=None):
            for w, row in self.evaluate(plan, weights, ingress).items():
                if w not in output or key(row) < key(output[w]):
                    output[w] = row
                if output is best and trigger_best is not None:
                    def fixed_key(value):
                        return value["trigger_loss"], value["wait_ms"], value["loss"]
                    if w not in trigger_best or fixed_key(row) < fixed_key(trigger_best[w]):
                        trigger_best[w] = row
        def strictly_worse(plan, ingress):
            # Full-band peak service is an optimistic frame bound for every slot arm.
            # Equality cannot be pruned because pre-wait and trigger losses break ties.
            optimistic = self.solo_met(ingress), None, None
            return all(self.measure(plan, optimistic, self.outcome(self.nominal_ingress, weights[w]), w)["loss"]
                       > best[w]["loss"] for w in WINDOWS)

        if self.engine == "slot":
            for plan in dict.fromkeys(candidates):
                if not plan.overlap:
                    add(best, plan)
        for i in range(self.horizon + 1):
            plan = plan_at(self.model, self.copy, self.trigger, i, self.slot, self.penalty, self.minimum_air)
            ingress = self.ingress(plan)
            if trigger_best is not None or self.engine != "slot" or not best or not strictly_worse(plan, ingress):
                add(best, plan, ingress)
        extended = best.copy()
        # Separate feasibility envelope for the two actions with extra compute.
        for plan in candidates:
            if plan.overlap:
                add(extended, plan)
        return best, extended


def weights_for(train):
    if train[0].engine == "upstream":
        return dict.fromkeys(WINDOWS, 1)
    from screen.ownpoint import grid_targets, oracle_intervals
    from screen.screen import frontier

    totals = defaultdict(lambda: [0, 0])
    for item in train:
        nominal = item.nominal_ingress
        control = MigrationPlan(item.trigger, item.trigger, 0)
        for w in WINDOWS:
            scores = {}
            for weight in WEIGHTS:
                outcome = item.outcome(nominal, weight)
                row = item.measure(control, outcome, outcome, w)
                scores[weight] = {"protected_met": row["control"], "protected_offered": row["offered"],
                                  "competitor_met": row["competitor_control"],
                                  "competitor_offered": row["competitor_offered"]}
            limits = item.trigger, item.trigger + slots(w, item.slot)
            points = frontier(item.control, item.warm, scores, limits, grid_targets(scores))
            intervals = oracle_intervals(scores, points)
            for weight, row in scores.items():
                totals[w, weight][0] += intervals[row["competitor_met"]][1] - row["protected_met"]
                totals[w, weight][1] -= row["protected_met"]
    return {w: min(WEIGHTS, key=lambda weight: (*totals[w, weight], f"EDF-drop-530@{weight:g}"))
            for w in WINDOWS}


def train_controllers(train, weights):
    all_train = defaultdict(list)
    for item in train:
        for policy, options in GRIDS.items():
            for params in options:
                for w, row in item.evaluate(item.plan(policy, params), weights).items():
                    all_train[policy, params, w].append(row)
    def rank(rows):
        # Charge mobility losses before commit, which are outside the specified cut-relative window.
        return (mean(r["loss"] + r["prewait_loss"] for r in rows),
                mean(r["loss"] for r in rows),
                -mean(r["competitor_met"] or 0 for r in rows),
                mean(r["overlap_ms"] for r in rows), mean(r["wait_ms"] for r in rows))

    choice = {(p, w): min(options, key=lambda params: rank(all_train[p, params, w]))
              for p, options in GRIDS.items() for w in WINDOWS}
    baseline = {}
    for method in ("M1", "M2", "M3", "M4"):
        for w in WINDOWS:
            selected = all_train[method, choice[method, w], w]
            budget = mean(row["overlap_ms"] for row in selected)
            grid = [(p, params) for p in ("B1", "B2", "B3") for params in GRIDS[p]
                    if mean(row["overlap_ms"] for row in all_train[p, params, w]) <= budget + 1e-9]
            # Use the strongest comparator on the brief's primary (commit-relative)
            # metric. Waiting costs still select the named operational arms.
            baseline[method, w] = min(grid, key=lambda entry: (mean(
                row["loss"] for row in all_train[(*entry, w)]), rank(all_train[(*entry, w)])))
    return all_train, choice, baseline


def run_cell(args):
    cell, engine, seeds_train, seeds_test, oracle, clock = args
    mark, cpu = perf_counter(), process_time()
    base = scenario(cell, clock)
    train = [SeedRun(cell, base, s, engine) for s in seeds_train]
    weights = weights_for(train)
    all_train, choice, strongest = train_controllers(train, weights)
    rows = []
    test_slot_runs = 0
    def add(seed, split, policy, params, w, row, selected, reference=""):
        rows.append(dict(cell=cell.id, **asdict(cell), region=cell.region, engine=engine,
                         clock=clock, split=split, seed=seed, window_ms=w, policy=policy,
                         params="/".join(map(str, params)), selected=int(selected),
                         baseline_for=reference, weight=weights[w], **row))
    for (policy, params, w), metrics in all_train.items():
        for seed, row in zip(seeds_train, metrics, strict=True):
            add(seed, "train", policy, params, w, row, params == choice[policy, w])
    for seed in seeds_test:
        item = SeedRun(cell, base, seed, engine)
        cached = {}
        all_plans = {}
        for p, options in GRIDS.items():
            for opts in options:
                # All slot arms support the same tuning grid on the competitor frontier.
                if engine == "slot" or p == "B3" or any(opts == choice[p, w] or (p, opts) in
                                    (strongest[m, w] for m in ("M1", "M2", "M3", "M4")) for w in WINDOWS):
                    plan = item.plan(p, opts)
                    all_plans[p, opts] = plan
                    cached[p, opts] = item.evaluate(plan, weights)
                    for w, row in cached[p, opts].items():
                        selected = opts == choice[p, w]
                        refs = [m for m in ("M1", "M2", "M3", "M4") if strongest[m, w] == (p, opts)]
                        add(seed, "test", p, opts, w, row, selected, "|".join(refs))
        if oracle:
            trigger_best = {} if engine == "upstream" else None
            ordinary, envelope = item.oracle(weights, all_plans.values(), trigger_best=trigger_best)
            for w in WINDOWS:
                for (p, opts), values in cached.items():
                    limit = envelope[w] if all_plans[p, opts].overlap else ordinary[w]
                    assert values[w]["loss"] >= limit["loss"], (cell.id, seed, p, opts, w)
                add(seed, "test", "OR", (), w, ordinary[w], True)
                add(seed, "test", "OR_overlap", (), w, envelope[w], True)
                if trigger_best is not None:
                    add(seed, "test", "OR_trigger", (), w, trigger_best[w], True)
        test_slot_runs += item.slot_runs
    return rows, (cell.id, perf_counter()-mark, process_time()-cpu,
                  sum(item.slot_runs for item in train), test_slot_runs)


def save_rows(path, rows):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", newline="") as stream:
        destination = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
        destination.writeheader()
        destination.writerows(rows)
    tmp.replace(path)


def read_manifest(path):
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            mb = int(row["mb"]) if row["mb"].isdecimal() else float(row["mb"])
            cell = Cell(mb, float(row["dynamic"]), int(row["gb_s"]), int(row["overhead"]),
                        int(row["fps"]), int(row["budget"]), float(row["load"]), int(row["rivals"]),
                        row["trigger"], int(row["penalty"]), int(row["limit"]), row["dirty"], int(row["update_hz"]))
            if row.get("cell", cell.id) != cell.id:
                raise ValueError(f"Manifest cell ID differs from its parameters: {row['cell']} != {cell.id}")
            yield cell


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("engine", choices=("upstream", "slot", "manifest"))
    cli.add_argument("--design", choices=("local", "full", "pilot", "mechanisms"), default="local")
    cli.add_argument("--cells", type=Path)
    cli.add_argument("--out", type=Path, required=True)
    cli.add_argument("--workers", type=int, choices=(1, 2, 3), default=1)
    cli.add_argument("--pilot", action="store_true")
    cli.add_argument("--clock", choices=("release", "arrival"), default="release")
    cli.add_argument("--no-oracle", action="store_true")
    cli.add_argument("--offset", type=int, default=0)
    cli.add_argument("--take", type=int)
    args = cli.parse_args()
    iterable = read_manifest(args.cells) if args.cells else {
        "local": local_grid, "full": full_grid, "pilot": pilot_cells,
        "mechanisms": mechanism_grid}[args.design]()
    cells = list(dict.fromkeys(iterable))[args.offset:]
    if args.take is not None:
        cells = cells[:args.take]
    if args.engine == "manifest":
        save_rows(args.out, [dict(cell=cell.id, region=cell.region, **asdict(cell)) for cell in cells])
        return
    args.out.mkdir(parents=True, exist_ok=True)
    train, test = (TRAIN[:1], TEST[:1]) if args.pilot else (TRAIN, TEST)
    save_rows(args.out / "manifest.csv",
              [dict(cell=cell.id, region=cell.region, **asdict(cell), clock=args.clock, engine=args.engine,
                    train=len(train), test=len(test), oracle=int(not args.no_oracle)) for cell in cells])
    tasks = [(cell, args.engine, train, test, not args.no_oracle, args.clock) for cell in cells]
    pending = []
    for task in tasks:
        raw = args.out / f"{task[0].id}.csv"
        if not raw.exists():
            pending.append(task)
            continue
        with raw.open(newline="") as stream:
            previous = list(csv.DictReader(stream))
        if ({row["seed"] for row in previous if row["split"] == "test"} != set(map(str, test))
                or {row["seed"] for row in previous if row["split"] == "train"} != set(map(str, train))
                or {row["clock"] for row in previous} != {args.clock}
                or {row["engine"] for row in previous} != {args.engine}
                or any(row["policy"] == "OR" for row in previous) == args.no_oracle):
            raise ValueError(f"Incompatible checkpoint {raw}")
    print(f"{args.engine} cells={len(cells)} remaining={len(pending)}", flush=True)

    def write(results):
        for index, (rows, timing) in enumerate(results, 1):
            cell, wall, cpu, n_train, n_test = timing
            save_rows(args.out / f"{cell}.csv", rows)
            print(f"{index}/{len(pending)} {cell} wall={wall:.4f} cpu_s={cpu:.4f} "
                  f"train_slot_runs={n_train} test_slot_runs={n_test}", flush=True)

    if args.workers == 1:
        write(map(run_cell, pending))
    else:
        with ProcessPoolExecutor(args.workers) as pool:
            write(future.result() for future in as_completed([pool.submit(run_cell, task) for task in pending]))


if __name__ == "__main__":
    main()

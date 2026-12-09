"""R1C paired timing and procedure premise test on the M10 simulator."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import replace
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
import sys
from time import perf_counter, process_time

from p3m.config import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED, WORKSPACE, realized_xr_load, xr_load
from p3m.policies import Spec
from p3m.sim import Episode

sys.path.append(str(Path(__file__).resolve().parents[1] / "screen"))
from ownpoint import grid_targets, oracle_intervals
from screen import frontier, scenario

TRAIN = tuple(range(18000, 18010))
TEST = tuple(range(28000, 28010))
DELAYS = (0, 10, 20, 50, 100)
CAPS = (50, 100, 200)
PENALTIES = (0, 2, 5, 10, 20)
WINDOWS = (100, 200)
WEIGHTS = (0.5, 1, 2, 4, 8)
PROCEDURES = ("G1", "G2", "G4", "G6")
PROFILES = ("xr", "cbr", "burst")
SPEEDS = (0.8333333333, 8.333333333)
WITNESS = (48000, 49000)

# Balanced local screening plan fixed before reading any outcomes.
LOCAL = (
    ("urban_micro_cg_g1", "G1", "nominal", 0.7, 1),
    ("urban_micro_cg_g1", "G1", "max-gap", 0.9, 4),
    ("urban_macro_vr_g3", "G3", "g3_break_ms=7", 0.9, 1),
    ("urban_macro_vr_g3", "G3", "g3_break_ms=159", 1.1, 4),
    ("n78_smec_tdd_cg_g2_g4", "G4", "nominal", 0.9, 1),
    ("urban_macro_vr_g3", "G4", "long-hold", 1.1, 4),
    ("urban_macro_vr_g3", "G4", "long-hold-240", 1.1, 4),
    ("n78_smec_tdd_cg_g2_g4", "G6", "g6_hold_ms=5", 0.7, 4),
    ("urban_macro_vr_g3", "G6", "g6_hold_ms=20", 1.1, 4),
    ("n78_smec_tdd_cg_g2_g4", "G2", "g2_overlap_ms=5", 0.9, 4),
    ("n78_smec_tdd_cg_g2_g4", "G5", "g5_intra_ratio=2", 0.7, 1),
    ("urban_micro_cg_g1", "G5", "g5_intra_ratio=3", 1.1, 1),
)


def design_key(job):
    return tuple(job[key] for key in ("regime", "generator", "variant", "load", "competitors"))


def manifest(path):
    with path.open() as handle:
        jobs = [json.loads(line)["job"] for line in handle]
    return {design_key(job): job for job in jobs if job["clock"] == "release"
            and job["load"] in (0.7, 0.9, 1.1)}


def choose_designs(jobs, mode):
    if mode == "pilot":
        keys = (LOCAL[5], LOCAL[8], LOCAL[3], LOCAL[1])
        return [(jobs[key], profile, speed) for key, profile, speed in
                zip(keys, ("burst", "xr", "cbr", "xr"),
                    (SPEEDS[1], SPEEDS[1], SPEEDS[0], SPEEDS[0]), strict=True)]
    if mode == "full":
        return list(product(jobs.values(), PROFILES, SPEEDS))
    if mode in ("local", "core"):
        profiles = PROFILES if mode == "local" else ("xr",)
        speeds = SPEEDS if mode == "local" else SPEEDS[:1]
        return list(product((jobs[key] for key in LOCAL), profiles, speeds))
    if mode == "stress":
        return [(jobs[key], profile, speed) for key in (LOCAL[1], LOCAL[3], LOCAL[5], LOCAL[8])
                for profile, speed in (("cbr", SPEEDS[0]), ("burst", SPEEDS[0]),
                                       ("cbr", SPEEDS[1]), ("burst", SPEEDS[1]))]
    if mode == "reduced":
        return [(jobs[key], profile, speed)
                for key, speed in ((LOCAL[1], SPEEDS[0]), (LOCAL[5], SPEEDS[1]))
                for profile in ("cbr", "burst")]
    if mode == "deadline":
        return list(product((jobs[LOCAL[i]] for i in (5, 8)), ("cbr", "burst"), SPEEDS))
    raise ValueError(mode)


def build_base(job, profile, speed, *, clock="release"):
    # Same production configurations and parameter validation as M10.
    base = scenario({**job, "clock": clock})
    t = base.traffic
    to_slots = lambda ms: round(ms / base.radio.slot_ms)
    end = t.cutover + to_slots(max(DELAYS) + max(WINDOWS)) + 1
    source_end = end + t.frame_jitter + 1
    stop = source_end + max(t.deadline, t.rival_deadline) + to_slots(20 + 66.5) + max(
        t.path_a, t.path_b, t.competitor_path, t.downtime)
    offset = t.cutover - t.offered_start
    level, peak, _, width, jitter = t.competitor_burst
    traffic = replace(t, competitor_profile=profile, offered_stop=source_end,
                      competitor_stop=source_end, competitor_burst=(level, peak, offset, width, jitter))
    return replace(base, traffic=traffic, stop=stop, score_end=end,
                   channel=replace(base.channel, speed_mps=speed))


def loaded_episode(base, trace, load):
    loaded, capacity, minimum, attainable = xr_load(base, trace, load)
    t = loaded.traffic
    if t.competitor_profile != "xr":
        per_slot = base.radio.slot_ms / 1000
        protected = t.frame_mean * t.fps * per_slot
        attainable = capacity * load >= protected
        minimum = protected / capacity if capacity else None
        rate = max(0, capacity * load - protected) / (t.bytes * t.competitors)
        level, peak, _, width, _ = t.competitor_burst
        # Match the mean of CBR and burst across the active source interval.
        burst_mean = level + (peak - level) * width / (t.competitor_stop - t.first)
        t = replace(t, competitor_rate=rate, burst_scale=rate / burst_mean,
                    extra_competitor_packets_per_slot=0)
        loaded = replace(loaded, traffic=t)
    return loaded, capacity, minimum, attainable


def frame_scores(episode, result):
    """Frame completion with and without the application in-order constraint."""
    completion = result.completed
    frames = []
    previous_resolved = {}
    for (ue, frame), members in sorted(episode.units.items()):
        if ue == -1:
            continue
        first = next(iter(members.values()))[0]
        deadline = first.deadline
        rx = max(min(completion.get(p.id, deadline + 1) for p in copies)
                 for copies in members.values())
        met = rx <= deadline
        in_order = met and previous_resolved.get(ue, -1) <= deadline
        # A missing frame expires at the end of its deadline slot.
        resolved = rx if met else deadline + 1
        previous_resolved[ue] = max(previous_resolved.get(ue, -1), resolved)
        frames.append((ue, frame, first.release, met, in_order))
    byte_rows = [(p.release, p.size, p.id in completion) for p in episode.packets if p.ue and p.frame is None]
    return frames, byte_rows


def counts(scored, lower, upper, *, reorder=False):
    frame_rows, byte_rows = scored
    protected_met = protected_offered = competitor_met = competitor_offered = 0
    for ue, _, release, met, ordered in frame_rows:
        if lower <= release <= upper:
            hit = ordered if reorder and ue == 0 else met
            if ue == 0:
                protected_offered += 1
                protected_met += hit
            else:
                competitor_offered += 1
                competitor_met += hit
    byte_met = byte_offered = 0
    for release, size, delivered in byte_rows:
        if lower <= release <= upper:
            byte_met += size * delivered
            byte_offered += size
    return dict(protected_met=protected_met, protected_offered=protected_offered,
                competitor_met=competitor_met, competitor_offered=competitor_offered,
                competitor_bytes=byte_met, competitor_offered_bytes=byte_offered)


def procedure(t, choice, *, long_hold=False, near=False):
    # Copy the settings from their M10 procedure generators without taking
    # their standalone path defaults. The path pair is common to all arms.
    from runs.e3_config import FIELDS, settings
    from math import ceil

    values = {key: numbers[0] for key, numbers in settings(choice).items()
              if key not in ("common_path_ms", "g1_delta_a_ms", "g1_delta_b_ms")}
    if choice == "G4" and long_hold:
        values.update(g4_hold_ms=66.5, g4_q_a_cap_frames=4, g4_mu_a_fps=120)
        if t.old_frame_fps == 240:
            values["g4_mu_a_fps"] = 240
    if choice == "G4" and near:
        values["g4_hold_ms"] = t.deadline * 0.5
    if choice == "G6" and long_hold:
        values["g6_hold_ms"] = 20
    if choice == "G6" and near:
        values["g6_hold_ms"] = t.deadline * 0.5
    updates = {FIELDS[key]: ceil(value / 0.5) if key.endswith("_ms") else value
               for key, value in values.items()}
    return replace(t, generator=choice, suppress_duplicates=choice == "G2", **updates)


def scenario_actions(traffic, mode, variant):
    if mode == "deadline":
        traffic = replace(traffic, **{"hold_slots" if traffic.generator == "G4"
                                      else "hold_flush": traffic.deadline})
    trigger = traffic.cutover
    actions = {}
    for cap in CAPS:
        actions["timing", "maintenance", cap, "unordered"] = {
            str(delta): replace(traffic, cutover=trigger + 2 * delta)
            for delta in DELAYS if delta <= cap}
    for penalty in PENALTIES:
        actions["timing", "mobility", penalty, "unordered"] = {
            str(delta): replace(traffic, cutover=trigger + 2 * delta,
                                forwarding_start=trigger if delta and penalty else None,
                                forwarding_slots=2 * penalty if delta else 0)
            for delta in DELAYS}
    if traffic.generator not in ("G2", "G5"):
        # At t_trig the two trigger types have the same inputs.
        choices = {name: procedure(traffic, name, long_hold=variant.startswith("long-hold")
                                   or variant == "g6_hold_ms=20",
                                   near=mode in ("stress", "reduced", "deadline"))
                   for name in PROCEDURES}
        for receiver in ("unordered", "in_order"):
            actions["procedure", "immediate", 0, receiver] = choices
    return actions


def edf(weight):
    return Spec(f"EDF-drop-530@{weight:g}", "EDF-drop", drop_margin=530, weight=weight)


def select_scheduler(train_cases, base):
    """Use M10 own-point selection, with fixed-size PDUs as units for byte-service profiles."""
    panel = {edf(weight).name: weight for weight in WEIGHTS}
    totals = {w: {name: [0, 0, 0] for name in panel} for w in WINDOWS}
    for control, simulate in train_cases:
        scored = {name: simulate(control.scenario.traffic, weight) for name, weight in panel.items()}
        byte_floor = base.traffic.competitor_profile != "xr"
        if byte_floor:
            # The oracle counts units. Each rival PDU has the same size in these
            # profiles, so the corresponding count is exactly a byte floor.
            packets = tuple(replace(p, frame=p.logical) if p.ue else p for p in control.packets)
            frame_control = Episode.build(control.scenario, control.seed, packets=packets,
                                          omitted=control.omitted, trace=control.trace)
        else:
            frame_control = replace(control, units={unit: members for unit, members in control.units.items()
                                                    if unit[0] >= 0})
        warm = frame_control.warmup()
        for w in WINDOWS:
            limits = (base.traffic.cutover, base.traffic.cutover + 2 * w)
            scores = {name: counts(out, *limits) for name, out in scored.items()}
            if byte_floor:
                for score in scores.values():
                    for quantity, byte_quantity in (("met", "bytes"), ("offered", "offered_bytes")):
                        score[f"competitor_{quantity}"] = score[f"competitor_{byte_quantity}"] // base.traffic.bytes
            points = frontier(frame_control, warm, scores, limits, grid_targets(scores))
            intervals = oracle_intervals(scores, points)
            for name, score in scores.items():
                lo, hi = intervals[score["competitor_met"]]
                met = score["protected_met"]
                sums = totals[w][name]
                sums[0] += lo - met
                sums[1] += hi - met
                sums[2] += met
    selected = {}
    for w, values in totals.items():
        def rank(name, endpoint):
            return values[name][endpoint], -values[name][2], name

        winner = min(panel, key=lambda name: rank(name, 1))
        certified = all(rank(winner, 1) <= rank(name, 0) for name in panel if name != winner)
        selected[w] = panel[winner], {"certified_minimizer": certified}
    return selected


def prepare_seed(base, job, seed):
    trace = base.channel.build(base.stop, base.traffic.competitors + 1, base.radio.max_mcs, seed + 102039)
    model, capacity, minimum, attainable = loaded_episode(base, trace, job["load"])
    control = Episode.build(replace(model, traffic=replace(model.traffic, generator="none")), seed, trace=trace)

    @lru_cache(maxsize=8)
    def simulate(traffic, weight):
        scenario = replace(model, traffic=traffic)
        episode = control if scenario == control.scenario else Episode.build(scenario, seed, trace=trace)
        return frame_scores(episode, episode.run(edf(weight)))

    return model, control, simulate, capacity, minimum, attainable


def paired_row(common, summary, control, wait_control, wait, action, receiver, legacy, service, fixed_time):
    if control["protected_offered"] != summary["protected_offered"]:
        raise AssertionError("Protected cohort differs across the matched pair")
    if control["competitor_offered"] != summary["competitor_offered"] or (
            control["competitor_offered_bytes"] != summary["competitor_offered_bytes"]):
        raise AssertionError("Competitor cohort differs across the matched pair")
    if wait_control["protected_offered"] != wait["protected_offered"]:
        raise AssertionError("Waiting cohort differs across the matched pair")
    loss = control["protected_met"] - summary["protected_met"]
    waiting = wait_control["protected_met"] - wait["protected_met"]
    return dict(**common, action=action, receiver=receiver, **summary,
                **{f"control_{key}": value for key, value in control.items()},
                loss=loss, waiting_loss=waiting,
                loss_charged=loss + (waiting if common["trigger"] == "mobility" else 0),
                waiting_offered=wait["protected_offered"],
                waiting_control_protected_met=wait_control["protected_met"],
                waiting_protected_met=wait["protected_met"],
                m10_lookback_loss=legacy,
                trigger_window_loss=fixed_time,
                **{f"shared_{key}": value for key, value in service.items() if key.startswith("competitor")},
                loss_pp=100 * loss / summary["protected_offered"] if summary["protected_offered"] else None)


def evaluate_seed(base, job, seed, prepared, selected, mode):
    model, control, simulate, capacity, minimum, attainable = prepared
    trigger = base.traffic.cutover
    realized = realized_xr_load(control, capacity, job["load"])
    cases = scenario_actions(model.traffic, mode, job["variant"])
    # Run each traffic/scheduler pair once, including settings shared by triggers.
    by_weight = {}
    for weight in dict.fromkeys(weight for weight, _ in selected.values()):
        by_weight[weight] = {
            t: simulate(t, weight) for t in dict.fromkeys(t for actions in cases.values() for t in actions.values())
        }
    rows = []
    for w, (weight, selection) in selected.items():
        reference = simulate(control.scenario.traffic, weight)
        for (family, trigger_type, parameter, receiver), actions in cases.items():
            for action, traffic in actions.items():
                score = by_weight[weight][traffic]
                cut = traffic.cutover
                high = cut + 2 * w
                ordered = receiver == "in_order"
                ctrl = counts(reference, cut, high, reorder=ordered)
                cutover = counts(score, cut, high, reorder=ordered)
                waiting_ctrl = counts(reference, trigger, cut - 1, reorder=ordered)
                waiting = counts(score, trigger, cut - 1, reorder=ordered)
                service = counts(score, trigger, trigger + 2 * (w + max(DELAYS)))
                lookback = max(traffic.deadline, traffic.hold_slots if traffic.generator == "G4" else 0)
                # For like-for-like procedure comparisons, one common pre-commit span.
                if family == "procedure":
                    lookback = max(traffic.deadline, actions["G4"].hold_slots)
                legacy = (counts(reference, cut - lookback, high, reorder=ordered)["protected_met"]
                          - counts(score, cut - lookback, high, reorder=ordered)["protected_met"])
                trigger_end = trigger + 2 * w
                fixed_time = (counts(reference, trigger, trigger_end, reorder=ordered)["protected_met"]
                              - counts(score, trigger, trigger_end, reorder=ordered)["protected_met"])
                common = dict(seed=seed, window_ms=w, family=family, trigger=trigger_type,
                              parameter_ms=parameter, weight=weight, c_ctrl_certified=selection["certified_minimizer"],
                              capacity_bytes_per_slot=capacity, minimum_load=minimum, load_attainable=attainable,
                              realized_load=realized["realized_pre_cutover_load"],
                              protected_first=int(cut), protected_last=int(high))
                rows.append(paired_row(common, cutover, ctrl, waiting_ctrl, waiting, action,
                                       receiver, legacy, service, fixed_time))
    return rows


def save_csv(path, rows):
    with path.with_suffix(".tmp").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    path.with_suffix(".tmp").replace(path)


def run_design(task):
    job, profile, speed, mode, out, clock = task
    label = "_".join(str(v) for v in (*design_key(job), profile, speed))
    path = out / f"{label}.csv"
    if path.exists():
        return label, "cached", 0, 0
    start, cpu = perf_counter(), process_time()
    train = WITNESS[:1] if mode == "pilot" else TRAIN
    test = WITNESS[1:] if mode == "pilot" else TEST
    base = build_base(job, profile, speed, clock=clock)
    cases = {seed: prepare_seed(base, job, seed) for seed in train}
    selected = select_scheduler([(cases[s][1], cases[s][2]) for s in train], base)
    rows = []
    for split, seeds in (("train", train), ("test", test)):
        for seed in seeds:
            inputs = cases.pop(seed) if seed in cases else prepare_seed(base, job, seed)
            common = dict(regime=job["regime"], generator=job["generator"], variant=job["variant"],
                          load=job["load"], competitors=job["competitors"], profile=profile, speed_mps=speed,
                          split=split)
            rows.extend(dict(**common, **row) for row in evaluate_seed(base, job, seed, inputs, selected, mode))
    save_csv(path, rows)
    return label, len(rows), process_time() - cpu, perf_counter() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("pilot", "core", "stress", "reduced", "deadline", "local", "full"))
    parser.add_argument("--workers", type=int, default=2, choices=(1, 2, 3))
    parser.add_argument("--clock", choices=("release", "arrival"), default="release")
    parser.add_argument("--design-offset", type=int, default=0)
    parser.add_argument("--design-count", type=int)
    parser.add_argument("--manifest", type=Path, default=WORKSPACE / "M10_v23/screen/production_manifest_6.jsonl")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    jobs = manifest(args.manifest)
    chosen = choose_designs(jobs, args.mode)
    end = None if args.design_count is None else args.design_offset + args.design_count
    chosen = chosen[args.design_offset:end]
    if not chosen:
        parser.error("No designs in the requested slice")
    metadata = dict(mode=args.mode, clock=args.clock, designs=len(chosen), full_manifest_count=len(jobs),
                    design_offset=args.design_offset, design_count=args.design_count,
                    workers=args.workers, manifest=str(args.manifest), bootstrap_draws=BOOTSTRAP_DRAWS,
                    bootstrap_seed=BOOTSTRAP_SEED, competitor_tune="xr_frames_or_fixed_size_pdus")
    config_path = args.out / "configuration.json"
    if config_path.exists():
        old = json.loads(config_path.read_text())
        if {k: v for k, v in old.items() if k != "workers"} != {
                k: v for k, v in metadata.items() if k != "workers"}:
            parser.error("The output directory already has another run configuration")
    print(json.dumps(metadata), flush=True)
    config_path.write_text(json.dumps(metadata, indent=2) + "\n")
    tasks = [(job, profile, speed, args.mode, args.out, args.clock) for job, profile, speed in chosen]
    if args.workers == 1:
        for result in map(run_design, tasks):
            print(*result, flush=True)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for future in as_completed(pool.submit(run_design, task) for task in tasks):
                print(*future.result(), flush=True)


if __name__ == "__main__":
    main()

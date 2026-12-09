"""Paired summaries, competitor frontier, mechanism diagnostics, and slot selection."""
import argparse
from collections import defaultdict
from contextlib import ExitStack
import csv
from dataclasses import asdict, replace
from functools import cache
from pathlib import Path
from statistics import mean
import zlib

import numpy as np

from runs.r1a import read_manifest, save_rows

METHODS = ("M1", "M2", "M3", "M4")
FACTORS = ("cell", "region", "mb", "dynamic", "gb_s", "overhead", "fps", "budget", "load", "rivals",
           "trigger", "penalty", "limit", "dirty", "update_hz", "engine", "clock", "window_ms")
MEASURES = ("control", "met", "offered", "loss", "loss_pp", "prewait_loss", "trigger_loss",
            "full_trigger_loss", "full_trigger_offered", "competitor_met",
            "competitor_control", "competitor_offered", "fixed_competitor_met", "fixed_competitor_control",
            "fixed_competitor_offered", "competitor_be_bytes", "competitor_be_control_bytes",
            "wait_ms", "break_ms", "overlap_ms", "realized_load")


def avg(rows, k):
    values = [float(row[k]) for row in rows if row.get(k, "") != ""]
    return mean(values) if values else None


def sum_of(rows, k):
    return sum(int(row[k]) for row in rows if row[k])


@cache
def draws(n):
    return np.random.default_rng(27183).integers(n, size=(2000, n))


def contrast(base, method):
    assert base.keys() == method.keys()
    a, b = zip(*((base[s], method[s]) for s in sorted(base)), strict=True)
    ref = np.array([int(row["loss"]) for row in a])
    alt = np.array([int(row["loss"]) for row in b])
    gain = ref - alt
    ix = draws(len(gain))
    boot = gain[ix].mean(axis=1)
    denom = ref[ix].mean(axis=1)
    ratio_ci = np.quantile(boot[denom > 0] / denom[denom > 0], (.025, .975)) if any(denom > 0) else [None, None]
    mean_ref = float(np.mean(ref))
    fixed_pp = 100 * (sum_of(b, "fixed_competitor_met") - sum_of(a, "fixed_competitor_met")) / sum_of(a, "fixed_competitor_offered")
    cut_rival_a = 100 * (sum_of(a, "competitor_control") - sum_of(a, "competitor_met")) / sum_of(a, "competitor_offered")
    cut_rival_b = 100 * (sum_of(b, "competitor_control") - sum_of(b, "competitor_met")) / sum_of(b, "competitor_offered")
    trigger_gains = np.array([int(before["trigger_loss"]) - int(after["trigger_loss"])
                              for before, after in zip(a, b, strict=True)])
    trigger_lo, trigger_hi = np.quantile(trigger_gains[ix].mean(axis=1), (.025, .975))
    full_gain = full_lo = full_hi = None
    if a[0].get("full_trigger_loss", "") != "":
        full_deltas = np.array([int(before["full_trigger_loss"]) - int(after["full_trigger_loss"])
                                for before, after in zip(a, b, strict=True)])
        full_gain = float(full_deltas.mean())
        full_lo, full_hi = map(float, np.quantile(full_deltas[ix].mean(axis=1), (.025, .975)))
    g = float(gain.mean())
    lo, hi = map(float, np.quantile(boot, (.025, .975)))
    relative = g / mean_ref if mean_ref > 0 else None
    total_gain, total_loss = int(gain.sum()), int(ref.sum())
    raw_target = total_loss > 0 and 2 * total_gain >= len(gain) and 5 * total_gain >= total_loss
    excess_overlap = sum(float(before["overlap_ms"]) > float(after["overlap_ms"]) + 1e-9
                         for before, after in zip(a, b, strict=True))
    overlap_eligible = avg(a, "overlap_ms") <= avg(b, "overlap_ms") + 1e-9
    return dict(n=len(a), base_loss=mean_ref, method_loss=float(alt.mean()),
                base_loss_pp=100*sum(ref)/sum_of(a, "offered"),
                method_loss_pp=100*sum(alt)/sum_of(b, "offered"),
                gain=g, gain_median=float(np.median(gain)), gain_lo=lo, gain_hi=hi,
                gain_pp=100*sum(ref)/sum_of(a, "offered")-100*sum(alt)/sum_of(b, "offered"),
                relative_gain=relative, relative_lo=ratio_ci[0], relative_hi=ratio_ci[1],
                trigger_gain=float(trigger_gains.mean()), trigger_gain_lo=float(trigger_lo),
                trigger_gain_hi=float(trigger_hi),
                full_trigger_gain=full_gain, full_trigger_gain_lo=full_lo, full_trigger_gain_hi=full_hi,
                prewait_gain=avg(a, "prewait_loss")-avg(b, "prewait_loss"),
                competitor_pp_delta=fixed_pp, cut_competitor_pp_delta=cut_rival_a-cut_rival_b,
                base_comp_met=sum_of(a, "competitor_met"), base_comp_offered=sum_of(a, "competitor_offered"),
                method_comp_met=sum_of(b, "competitor_met"), method_comp_offered=sum_of(b, "competitor_offered"),
                base_be_bytes=avg(a, "competitor_be_bytes"), method_be_bytes=avg(b, "competitor_be_bytes"),
                be_paired_seeds=sum(before["competitor_be_bytes"] != "" and after["competitor_be_bytes"] != ""
                                    for before, after in zip(a, b, strict=True)),
                base_overlap_ms=avg(a, "overlap_ms"), method_overlap_ms=avg(b, "overlap_ms"),
                base_wait_ms=avg(a, "wait_ms"), method_wait_ms=avg(b, "wait_ms"),
                base_break_ms=avg(a, "break_ms"), method_break_ms=avg(b, "break_ms"),
                overlap_eligible=int(overlap_eligible), baseline_exceeds_overlap_seeds=excess_overlap,
                raw_target=int(raw_target),
                ci_positive=int(lo > 0),
                passes=int(2 * total_loss >= len(gain) and raw_target and lo > 0
                           and fixed_pp >= -1 and cut_rival_a-cut_rival_b >= -1 and overlap_eligible))


def add_frontier(arms, factors, out):
    points = []
    for key, samples in arms.items():
        p, option = key
        if p.startswith("OR"):
            continue
        rows = list(samples.values())
        pp = 100 * (sum_of(rows, "fixed_competitor_control") - sum_of(rows, "fixed_competitor_met")) / sum_of(rows, "fixed_competitor_offered")
        points.append(dict(**factors, policy=p, params=option, n=len(rows), loss=avg(rows, "loss"),
                           competitor_loss_pp=pp, competitor_met=sum_of(rows, "fixed_competitor_met"),
                           competitor_offered=sum_of(rows, "fixed_competitor_offered"),
                           overlap_ms=avg(rows, "overlap_ms"), be_bytes=avg(rows, "competitor_be_bytes"),
                           be_seed_count=sum(r["competitor_be_bytes"] != "" for r in rows)))
    for a in points:
        axes = ("loss", "competitor_loss_pp", "overlap_ms")
        a["dominated"] = a["dominated_with_be"] = 0
        for b in points:
            if all(b[k] <= a[k] for k in axes):
                better = any(b[k] < a[k] for k in axes)
                be_a, be_b = a["be_bytes"] or 0, b["be_bytes"] or 0
                a["dominated"] |= int(better)
                a["dominated_with_be"] |= int(be_b >= be_a and (better or be_b > be_a))
    out.extend(points)


def score_cells(raw, overlay=None):
    files = {file.name: file for file in raw.glob("*.csv") if file.name != "manifest.csv"}
    if overlay is not None:
        overrides = {file.name: file for file in overlay.glob("*.csv") if file.name != "manifest.csv"}
        if not overrides.keys() <= files.keys():
            raise ValueError("Overlay contains cells absent from the original screen")
        files.update(overrides)
    manifest = {f"{cell.id}.csv" for cell in read_manifest(raw / "manifest.csv")}
    if manifest != files.keys():
        raise ValueError(f"Incomplete or inconsistent screen: {len(files)}/{len(manifest)} cells")
    for name in sorted(files):
        file = files[name]
        summaries, contrasts, frontier = [], [], []
        windows = defaultdict(list)
        with file.open(newline="") as stream:
            for row in csv.DictReader(stream):
                if row["split"] == "test":
                    windows[row["window_ms"]].append(row)
        for items in windows.values():
            factors = {f: items[0][f] for f in FACTORS}
            selected = defaultdict(dict)
            arms = defaultdict(dict)
            strongest = defaultdict(dict)
            for row in items:
                seed, policy, params = int(row["seed"]), row["policy"], row["params"]
                arms[policy, params][seed] = row
                if row["selected"] == "1":
                    selected[policy][seed] = row
                for m in filter(None, row["baseline_for"].split("|")):
                    strongest[m][seed] = row
            if factors["engine"] == "slot":
                add_frontier(arms, factors, frontier)
            for policy, samples in selected.items():
                rows = list(samples.values())
                summaries.append(dict(**factors, policy=policy, params=rows[0]["params"], n=len(rows),
                                      **{k: avg(rows, k) for k in MEASURES},
                                      met_total=sum_of(rows, "met"), control_total=sum_of(rows, "control"),
                                      offered_total=sum_of(rows, "offered"),
                                      comp_met_total=sum_of(rows, "competitor_met"),
                                      comp_offered_total=sum_of(rows, "competitor_offered"),
                                      unattainable=sum(row["target_attainable"] == "False" for row in rows),
                                      weight=rows[0]["weight"]))
            ordinary = selected.get("OR")
            for method in METHODS:
                values = selected[method]
                options = {"strongest": strongest[method], "B0": selected["B0"], "B1": selected["B1"],
                           "B2": selected["B2"], "B3": selected["B3"]}
                if method in ("M3", "M4"):
                    options["M1"] = selected["M1"]
                    options["M2"] = selected["M2"]
                if method == "M4":
                    options["M3"] = selected["M3"]
                if ordinary:
                    options["OR"] = selected["OR_overlap"] if method == "M4" else ordinary
                for name, baseline in options.items():
                    ref = next(iter(baseline.values()))
                    # G here is always reference loss minus method loss.
                    numbers = contrast(baseline, values)
                    contrasts.append(dict(**factors, method=method, baseline=name, baseline_policy=ref["policy"],
                                          baseline_params=ref["params"], method_params=next(iter(values.values()))["params"],
                                          **numbers))
        yield {"summary": summaries, "contrasts": contrasts, "frontier": frontier}


def update_selection_scores(scores, comparisons):
    for row in comparisons:
        if row["baseline"] == "strongest" and row["window_ms"] == "200" and row["overlap_eligible"]:
            best = scores[row["cell"]]
            best[0] = max(best[0], row["gain"])
            best[1] = max(best[1], row["base_loss"])


def selection(raw, scores, n):
    manifest = {cell.id: cell for cell in read_manifest(raw / "manifest.csv")}
    # The two reformulations keep their original baseline cell for direct comparison.
    top_anchor = sorted((c for c in manifest.values() if c.region == "source_anchored_scenario"),
                        key=lambda c: (scores[c.id][0], scores[c.id][1], -c.limit, c.id), reverse=True)[0]
    variants = [top_anchor, replace(top_anchor, dirty="wide" if top_anchor.dirty == "burst" else "narrow"),
                replace(top_anchor, fps=120 if top_anchor.fps < 120 else 90)]
    target = sorted(manifest.values(), key=lambda c: (scores[c.id][0], scores[c.id][1], c.id), reverse=True)
    # Add promising cells, one high-load stress, and representative comparisons across mobility and traffic.
    choices = list(dict.fromkeys(variants + [target[0]]))
    for condition in (lambda c: c.mb >= 50 and scores[c.id][0] > 0,
                      lambda c: c.trigger == "maintenance" and scores[c.id][0] > 0,
                      lambda c: c.trigger == "mobility" and c.penalty >= 10 and c.limit <= 100,
                      lambda c: c.load == 1.1 and c.rivals == 4 and c.limit <= 50,
                      lambda c: c.region == "source_anchored_scenario" and scores[c.id][0] <= 0,
                      lambda c: c.rivals == 1 and c.trigger == "maintenance",
                      lambda c: c.mb == 200 and c.gb_s == 1 and c.limit == 50):
        selected = next((c for c in target if condition(c) and c not in choices), None)
        if selected is not None:
            choices.append(selected)
    # Deterministic sample of the remaining regions, without using their losses for ordering.
    remainder = sorted(manifest.values(), key=lambda c: zlib.crc32(c.id.encode()))
    return list(dict.fromkeys(choices + remainder))[:n]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("raw", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--pick-slot", type=int)
    p.add_argument("--only-pick", action="store_true")
    p.add_argument("--overlay", type=Path)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    counts = dict.fromkeys(("summary", "contrasts", "frontier"), 0)
    scores = defaultdict(lambda: [-float("inf"), 0])
    output = {}
    with ExitStack() as stack:
        for datasets in score_cells(args.raw, args.overlay):
            if args.pick_slot:
                update_selection_scores(scores, datasets["contrasts"])
            for name, rows in datasets.items():
                counts[name] += len(rows)
                if rows and not args.only_pick:
                    if name not in output:
                        stream = stack.enter_context((args.out / f"{name}.csv.tmp").open("w", newline=""))
                        output[name] = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
                        output[name].writeheader()
                    output[name].writerows(rows)
    for name in output:
        (args.out / f"{name}.csv.tmp").replace(args.out / f"{name}.csv")
    if args.pick_slot:
        selected = selection(args.raw, scores, args.pick_slot)
        save_rows(args.out / "slot_candidates.csv",
                  [dict(cell=c.id, region=c.region, **asdict(c)) for c in selected])
    print(f"policy_summary={counts['summary']} paired_comparisons={counts['contrasts']} frontier={counts['frontier']}")


if __name__ == "__main__":
    main()

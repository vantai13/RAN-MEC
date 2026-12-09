"""Rescore paired R1B evaluations and preserve cell-level trade-offs."""

from argparse import ArgumentParser
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from statistics import mean

from bridge_eval import INCUMBENT, active_arms
from bridge_experiment import TEST
from bridge_summary import compare, interval, loss, write_csv

CELL = ("cell", "regime", "generator", "variant", "load", "competitors", "panel_offset", "window_ms")
CLASS_COUNTERS = tuple(f"{prefix}{label}_{count}"
                       for prefix in ("", "m10_")
                       for label in ("never_ingressed", "dead", "urgent", "fresh")
                       for count in ("n", "rescued", "harmed"))
SERVICE = ("be_bytes", "dead_bytes", "late_bytes", "dead_prb_equiv", "late_prb_equiv")
REORDER = ("reorder_eligible", "reorder_ingress", "reorder_delivery_eligible",
           "reorder_delivery", "hold_released_early")


def read_panel(path, seeds):
    cases = defaultdict(dict)
    with open(path, newline="") as file:
        for row in DictReader(file):
            key = tuple(row[k] for k in CELL)
            choice = row["target"], row["arm"], int(row["seed"])
            assert choice not in cases[key]
            cases[key][choice] = row
    for key, caseset in sorted(cases.items()):
        assert {s for _, _, s in caseset} == set(seeds)
        tracks = sorted({t for t, _, _ in caseset})
        arms = active_arms(key[2])
        paired = {(target, arm): [caseset[target, arm, s] for s in seeds]
                  for target in tracks for arm in arms}
        assert len(caseset) == len(tracks) * len(arms) * len(seeds)
        for track in tracks:
            incumbent, = {caseset[track, arm, s]["baseline"] for arm in arms for s in seeds}
            assert incumbent in INCUMBENT
            for s in seeds:
                ref = caseset[track, incumbent, s]
                for arm in arms:
                    row = caseset[track, arm, s]
                    for branch in ("control", "cutover"):
                        for who in ("p", "c"):
                            assert row[f"{branch}_{who}_offered"] == ref[f"{branch}_{who}_offered"]
                            assert 0 <= int(row[f"{branch}_{who}_met"]) <= int(row[f"{branch}_{who}_offered"])
                    assert row["attainable"] == ref["attainable"]
        yield dict(zip(CELL, key, strict=True)), paired


def baseline_frontier(incumbents, method):
    """Compare mean protected service at the candidate's achieved rival service."""
    def count(series, field):
        return sum(int(r[f"cutover_{field}"]) for r in series)

    target = count(method, "c_met")
    points = [(count(arm, "c_met"), count(arm, "p_met"), key, arm)
              for key, arm in incumbents.items()]
    alternatives = [(p, key, key, 1, arm, arm) for c, p, key, arm in points if c >= target]
    for left, right in combinations(sorted(points), 2):
        c0, p0, key0, arm0 = left
        c1, p1, key1, arm1 = right
        if c0 < target < c1:
            w = Fraction(c1 - target, c1 - c0)
            alternatives.append((w * p0 + (1 - w) * p1, key0, key1, w, arm0, arm1))
    beyond = not alternatives
    if beyond:
        alternatives = [(p, key, key, 1, arm, arm) for _, p, key, arm in points]

    def rank(point):
        protected, key0, key1, mix, arm0, arm1 = point
        mixed_loss = mix * sum(map(loss, arm0)) + (1 - mix) * sum(map(loss, arm1))
        return protected, -mixed_loss, key0 == key1, key0, key1

    protected, key0, key1, mix, arm0, arm1 = max(alternatives, key=rank)
    protected, mix = float(protected), float(mix)
    base_losses = [mix * loss(a) + (1 - mix) * loss(b) for a, b in zip(arm0, arm1, strict=True)]
    gains = [base - loss(m) for base, m in zip(base_losses, method, strict=True)]
    lo, hi = interval(gains)
    n = len(method)
    advantage = (count(method, "p_met") - protected) / n
    base_loss, gain = mean(base_losses), mean(gains)
    relative = gain / base_loss if base_loss > 0 else None
    return dict(frontier_baseline_0="/".join(key0), frontier_baseline_1="/".join(key1),
                frontier_weight_0=mix, frontier_beyond_incumbent_rival_range=beyond,
                frontier_rival_met=target / n, frontier_baseline_p_met=protected / n,
                matched_frontier_delta=advantage, frontier_base_loss=base_loss,
                frontier_gain=gain, frontier_relative_gain=relative, frontier_ci_lo=lo, frontier_ci_hi=hi,
                frontier_dominates=advantage > 0 and base_loss >= .5 and gain >= .5
                and relative >= .20 and lo > 0)


def panel_stats(path, seeds, primary):
    for key, panel in read_panel(path, seeds):
        incumbent = next(r["baseline"] for (t, _), arm in panel.items() if t == primary for r in arm)
        common = panel[primary, incumbent]
        incumbents = {key: options for key, options in panel.items() if key[1] in INCUMBENT}
        for (track, arm), method in sorted(panel.items()):
            row = method[0]
            together = panel[track, row["baseline"]]
            stats = compare(list(zip(common, method, strict=True)))
            own_stats = compare(list(zip(together, method, strict=True)))
            frontier = baseline_frontier(incumbents, method)
            floor_bound = stats["rival_gain_pp"] >= -1
            tests = stats["base_loss"] >= .5 and stats["mean_gain"] >= .5 and stats["relative_gain"] >= .20
            flags = dict(loss_cell=stats["base_loss"] >= .5, reaches_magnitude=tests,
                         positive_ci=stats["ci_lo"] > 0, within_rival_floor=bool(floor_bound),
                         qualified=tests and stats["ci_lo"] > 0 and bool(floor_bound),
                         qualified_frontier=tests and frontier["frontier_dominates"])
            realized_loads = [float(r["realized_pre_cutover_load"]) for r in method
                              if r["realized_pre_cutover_load"]]
            result = dict(**key, arm=arm, target=track, baseline=incumbent,
                          paired_baseline=row["baseline"], configured_offset_ms=row["offset_ms"],
                          used_cn_ms=row["used_cn_ms"], scheduler=row["spec"], knobs=row["knobs"],
                          attainable_seeds=sum(r["attainable"] == "True" for r in method),
                          load_defined_seeds=len(realized_loads),
                          mean_realized_load=mean(realized_loads) if realized_loads else None,
                          **stats, **flags, **frontier, own_floor_gain=own_stats["mean_gain"],
                          own_floor_rival_gain_pp=own_stats["rival_gain_pp"])
            for tag in (*REORDER, *SERVICE, *(f"m10_{k}" for k in SERVICE)):
                result[f"baseline_{tag}"] = sum(float(r[tag]) for r in common)
                result[f"method_{tag}"] = sum(float(r[tag]) for r in method)
            for tag in CLASS_COUNTERS:
                result[tag] = sum(int(r[tag]) for r in method)
            for tag in ("", "m10_"):
                frame_delta = sum(result[f"{tag}{label}_rescued"] - result[f"{tag}{label}_harmed"]
                                  for label in ("urgent", "fresh", "dead", "never_ingressed"))
                p = f"cutover_{tag}p_met"
                assert frame_delta == sum(int(m[p]) - int(b[p])
                                          for b, m in zip(together, method, strict=True))
            yield result


def regions(rows, primary):
    groupings = {
        "all": (), "generator": ("generator",), "nominal_load": ("load",),
        "rivals": ("competitors",), "profile": ("regime",), "cn_offset": ("panel_offset",),
        "variant": ("generator", "variant"), "generator_load_rivals": ("generator", "load", "competitors"),
    }
    buckets = defaultdict(list)
    for r in rows:
        if r["target"] != primary:
            continue
        for region, fields in groupings.items():
            group = "/".join(r[f] for f in fields) or "all"
            domain = "tuned" if r["panel_offset"] == "tuned" else "configured"
            buckets[domain, region, group, r["arm"], r["window_ms"]].append(r)
    for (domain, region, group, arm, ms), items in sorted(buckets.items()):
        gain = [r["mean_gain"] for r in items]
        yield dict(domain=domain, region=region, group=group, arm=arm, window_ms=ms,
                   cells=len(items), seed_observations=sum(r["n"] for r in items),
                   p_offered=sum(r["offered"] for r in items), c_offered=sum(r["rival_offered"] for r in items),
                   loss_cells=sum(r["loss_cell"] for r in items), qualified=sum(r["qualified"] for r in items),
                   above_magnitude=sum(r["reaches_magnitude"] for r in items),
                   positive_ci=sum(r["positive_ci"] for r in items),
                   help_cells=sum(v > 0 for v in gain), harm_cells=sum(v < 0 for v in gain),
                   mean_base_loss=mean(r["base_loss"] for r in items), mean_method_loss=mean(r["method_loss"] for r in items),
                   mean_gain=mean(gain), minimum_gain=min(gain), maximum_gain=max(gain),
                   mean_base_p_met=mean(r["base_p_met"] for r in items),
                   mean_method_p_met=mean(r["method_p_met"] for r in items),
                   mean_base_rival=mean(r["rival_base_met"] for r in items),
                   mean_method_rival=mean(r["rival_method_met"] for r in items),
                   mean_rival_gain_pp=mean(r["rival_gain_pp"] for r in items),
                   rival_harm_cells=sum(r["rival_gain_pp"] < -1 for r in items),
                   control_cells=sum(r["generator"] in ("G2", "G5") for r in items),
                   **{k: sum(r[k] for r in items) for k in CLASS_COUNTERS})


def verdict(rows, primary):
    groups = defaultdict(list)
    for r in rows:
        domain = "tuned" if r["panel_offset"] == "tuned" else "configured"
        groups[domain, r["cell"], r["panel_offset"], r["window_ms"]].append(r)
    by_domain = defaultdict(list)
    for (domain, _, _, _), cell in groups.items():
        main = next(row for row in cell if row["arm"] == row["baseline"] and row["target"] == primary)
        by_domain[domain].append((main, cell))
    for domain, items in sorted(by_domain.items()):
        for generator in ("all", "G1", "G2", "G3", "G4", "G5", "G6"):
            selected = [(m, c) for m, c in items if generator in ("all", m["generator"])]
            loss_cells = [cells for main, cells in selected if main["loss_cell"]]
            main_arms = ("S1", "S2", "S3", "S4")
            reforms = ("RC2", "RG")
            counts = {}
            for label, choices in (
                ("primary_common", main_arms), ("including_reforms", main_arms + reforms),
                *((a, (a,)) for a in main_arms + ("RC0",) + reforms),
            ):
                counts[f"magnitude_{label}"] = sum(any(r["arm"] in choices and r["reaches_magnitude"]
                                                       for r in cell if r["target"] == primary)
                                                   for cell in loss_cells)
                counts[f"qualified_{label}"] = sum(any(r["arm"] in choices and r["qualified"]
                                                       for r in cell if r["target"] == primary)
                                                   for cell in loss_cells)
                counts[f"qualified_frontier_{label}"] = sum(any(r["arm"] in choices
                                                                and r["qualified_frontier"]
                                                                for r in cell) for cell in loss_cells)
                counts[f"qualified_frontier_within_range_{label}"] = sum(
                    any(r["arm"] in choices and r["qualified_frontier"]
                        and not r["frontier_beyond_incumbent_rival_range"] for r in cell)
                    for cell in loss_cells)
            yield dict(domain=domain, generator=generator, cells=len(selected), loss_cells=len(loss_cells),
                       best_S0=sum(m["baseline"] == "S0" for m, _ in selected), **counts)


def mechanisms(raw, seeds, primary):
    groups = defaultdict(list)
    for key, panel in read_panel(raw, seeds):
        if key["panel_offset"] != "tuned":
            continue
        for (target, arm), method in panel.items():
            if target != primary:
                continue
            base = panel[target, method[0]["baseline"]]
            groups[key["generator"], key["window_ms"], arm].extend(zip(base, method, strict=True))
            if arm == "RC2":
                groups[key["generator"], key["window_ms"], "RC2_vs_RC0"].extend(
                    zip(panel[target, "RC0"], method, strict=True))
    for (generator, ms, arm), pairs in sorted(groups.items()):
        stats = compare(pairs)
        clustered = defaultdict(list)
        absolute = defaultdict(list)
        for base, method in pairs:
            seed = int(method["seed"])
            clustered[seed].append(loss(base) - loss(method))
            absolute[seed].append(int(method["cutover_p_met"]) - int(base["cutover_p_met"]))
        lo, hi = interval([mean(clustered[s]) for s in seeds])
        cut_lo, cut_hi = interval([mean(absolute[s]) for s in seeds])
        stats.update(ci_lo=lo, ci_hi=hi)
        matched_spec = sum(b["spec"] == m["spec"] for b, m in pairs)
        row = dict(generator=generator, window_ms=ms, arm=arm, pairs=len(pairs), seeds=len(seeds),
                   matched_scheduler_pairs=matched_spec, cluster_gain_ci_lo=lo, cluster_gain_ci_hi=hi,
                   cluster_absolute_ci_lo=cut_lo, cluster_absolute_ci_hi=cut_hi, **stats)
        for tag in (*REORDER, *SERVICE, *(f"m10_{k}" for k in SERVICE)):
            row[f"baseline_{tag}"] = sum(float(b.get(tag, 0)) for b, _ in pairs)
            row[f"method_{tag}"] = sum(float(m.get(tag, 0)) for _, m in pairs)
        for tag in CLASS_COUNTERS:
            row[tag] = None if arm == "RC2_vs_RC0" else sum(int(m[tag]) for _, m in pairs)
        yield row


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("prefix", type=Path)
    parser.add_argument("--seed", action="append", type=int)
    parser.add_argument("--primary", choices=("common", "loss"), default="common")
    args = parser.parse_args()
    rows = list(panel_stats(args.raw, args.seed or tuple(TEST), args.primary))
    for name, records in (
        ("cells", rows), ("regions", regions(rows, args.primary)), ("verdict", verdict(rows, args.primary)),
        ("mechanism", mechanisms(args.raw, args.seed or tuple(TEST), args.primary)),
    ):
        write_csv(args.prefix.with_name(f"{args.prefix.name}_{name}.csv"), records)


if __name__ == "__main__":
    main()

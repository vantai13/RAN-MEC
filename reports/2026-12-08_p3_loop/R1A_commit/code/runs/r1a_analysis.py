"""Tabulate the decision rule and isolate the three proposed mechanisms."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path
from statistics import mean


CELL_FACTORS = ("mb", "dynamic", "gb_s", "overhead", "fps", "budget", "load", "rivals", "trigger", "limit")
BOUNDARIES = (0, .1, .35, .7, 1, 1.5, 2.5, float("inf"))


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    if rows:
        with path.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=tuple(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def verdict(rows):
    groups = defaultdict(list)
    for row in rows:
        if row["baseline"] == "strongest":
            groups[row["engine"], row["clock"], row["window_ms"], row["region"]].append(row)
    output = []
    for (engine, clock, w, region), values in sorted(groups.items()):
        cells = {row["cell"] for row in values}
        eligible = [row for row in values if row["overlap_eligible"] == "1"]
        loss = [row for row in eligible if float(row["base_loss"]) >= .5]
        def count(rows):
            return len({row["cell"] for row in rows})
        output.append(dict(engine=engine, clock=clock, window_ms=w, region=region, cells=len(cells),
                           loss_cells=count(loss), effect_cells=count([r for r in loss if r["ci_positive"] == "1"]),
                           raw_target_cells=count([r for r in loss if r["raw_target"] == "1"]),
                           passing_cells=count([r for r in loss if r["passes"] == "1"]),
                           passing_equal_compute_each_seed=count([r for r in loss if r["passes"] == "1"
                                                                  and r["baseline_exceeds_overlap_seeds"] == "0"]),
                           passing_and_positive_trigger_ci=count([r for r in loss if r["passes"] == "1"
                                                                and float(r["trigger_gain_lo"]) > 0]),
                           any_positive_ci=count([r for r in eligible if r["ci_positive"] == "1"]),
                           any_negative_ci=count([r for r in eligible if float(r["gain_hi"]) < 0]),
                           best_gain=max(float(r["gain"]) for r in eligible)))
    return output


def compare_b3(rows):
    cells = defaultdict(list)
    for row in rows:
        if row["baseline"] == "B3":
            cells[row["cell"], row["window_ms"]].append(row)
    winners = []
    for values in cells.values():
        nearest = max(values, key=lambda r: float(r["gain"]))
        if float(nearest["gain"]) < 0:
            winners.append(dict(**{k: nearest[k] for k in ("cell", "region", "window_ms", "method", "n",
                                "base_loss", "method_loss", "gain", "gain_lo", "gain_hi", "trigger_gain",
                                "base_overlap_ms", "method_overlap_ms", "competitor_pp_delta",
                                "base_comp_met", "base_comp_offered", "method_comp_met", "method_comp_offered")},
                                b3_protects_without_lower_fixed_rival_rate=int(all(
                                    float(r["competitor_pp_delta"]) <= 0 for r in values))))
    return winners


def alignment(rows):
    result = []
    for row in rows:
        if row["method"] != "M1" or row["baseline"] != "B2":
            continue
        ratio = float(row["base_break_ms"]) * float(row["fps"]) / 1000
        result.append(dict(**{k: row[k] for k in ("cell", "region", "fps", "overhead", "window_ms", "n", "gain",
                                                 "gain_lo", "gain_hi", "trigger_gain")}, ratio=ratio,
                           controlled=int(row["update_hz"] == "0"), base_break_ms=row["base_break_ms"]))
    return result


def alignment_binned(rows):
    output = []
    for w in ("100", "200"):
        for lo, hi in zip(BOUNDARIES, BOUNDARIES[1:]):
            group = [r for r in rows if not r["controlled"] and r["window_ms"] == w and lo <= r["ratio"] < hi]
            if group:
                output.append(dict(window_ms=w, ratio_lo=lo, ratio_hi=hi, cells=len(group),
                                   mean_gain=mean(float(r["gain"]) for r in group),
                                   trigger_gain=mean(float(r["trigger_gain"]) for r in group)))
    return output


def dirty_pairs(rows):
    matched = defaultdict(dict)
    for row in rows:
        if row["method"] == "M3" and row["baseline"] == "M1" and row["update_hz"] != "0":
            key = tuple(row[k] for k in (*CELL_FACTORS, "penalty", "update_hz", "window_ms"))
            matched[key][row["dirty"]] = row
    result = []
    for key, patterns in matched.items():
        for pattern in ("narrow", "burst", "wide"):
            if "uniform" not in patterns or pattern not in patterns:
                continue
            uniform, burst = patterns["uniform"], patterns[pattern]
            result.append(dict(**dict(zip((*CELL_FACTORS, "penalty", "update_hz", "window_ms"), key, strict=True)),
                               pattern=pattern, n=burst["n"], gain_uniform=uniform["gain"], gain_burst=burst["gain"],
                               burst_increment=float(burst["gain"]) - float(uniform["gain"]),
                               trigger_increment=float(burst["trigger_gain"]) - float(uniform["trigger_gain"])))
    return result


def mobility(rows):
    matched = defaultdict(dict)
    for row in rows:
        if row["trigger"] == "mobility":
            key = tuple(row[k] for k in (*CELL_FACTORS, "dirty", "update_hz", "window_ms", "policy"))
            matched[key][int(row["penalty"])] = row
    grouped = defaultdict(list)
    for items in matched.values():
        if len(items) == 5:
            for penalty, row in items.items():
                grouped[row["window_ms"], row["policy"], penalty].append(row)
    return [dict(window_ms=w, policy=policy, penalty_ms=penalty, matched_cells=len(values),
                 wait_ms=mean(float(r["wait_ms"]) for r in values), loss=mean(float(r["loss"]) for r in values),
                 trigger_loss=mean(float(r["trigger_loss"]) for r in values),
                 prewait_loss=mean(float(r["prewait_loss"]) for r in values))
            for (w, policy, penalty), values in sorted(grouped.items())]


def plot_alignment(points, binned, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(10.2, 3.7), layout="constrained")
    for fps in ("60", "90", "120"):
        data = sorted((r for r in points if r["controlled"] and r["fps"] == fps and r["window_ms"] == "200"),
                      key=lambda row: row["ratio"])
        axes[0].plot([r["ratio"] for r in data], [float(r["gain"]) for r in data], "o-", ms=3.5,
                     label=f"{fps} fps")
    for w, style in (("100", "o-"), ("200", "s-")):
        data = [r for r in binned if r["window_ms"] == w]
        labels = [f"≥ {r['ratio_lo']:g}" if r["ratio_hi"] == float("inf") else
                  f"[{r['ratio_lo']:g}, {r['ratio_hi']:g})" for r in data]
        axes[1].plot(labels,
                     [r["mean_gain"] for r in data], style, ms=4, label=f"W = {w} ms")
        if w == "200":
            axes[1].plot(labels, [r["trigger_gain"] for r in data], "^--", ms=4,
                         color="#43745a", label="W = 200 ms from trigger")
    axes[0].set_title("Maintenance without dirty writes, W = 200 ms")
    axes[1].set_title("Mixed migration scenarios, bin means")
    axes[1].tick_params(axis="x", labelrotation=20, labelsize=8)
    for axis in axes:
        axis.axhline(0, color="0.45", lw=.8)
        axis.set_xlabel("B2 break / frame period")
        axis.set_ylabel("M1 gain over B2 (frames / cutover)")
        axis.legend(frameon=False)
        axis.spines[["right", "top"]].set_visible(False)
        axis.grid(axis="y", alpha=.18)
    fig.savefig(path, dpi=170)


def plot_frontier(rows, cells, path, *, best_effort=False):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, len(cells), squeeze=False, figsize=(5.2 * len(cells), 3.9),
                             layout="constrained")
    groups = (("B0–B2", ("B0", "B1", "B2"), "#406b93", "o"),
              ("B3", ("B3",), "#2c8651", "^"),
              ("M1–M3", ("M1", "M2", "M3"), "#bd651b", "s"),
              ("M4", ("M4",), "#972a48", "D"))
    dominance = "dominated_with_be" if best_effort else "dominated"
    x_metric = "be_bytes" if best_effort else "competitor_loss_pp"
    x_scale = 1e6 if best_effort else 1
    for axis, cell in zip(axes[0], cells, strict=True):
        data = [r for r in rows if r["cell"] == cell and r["window_ms"] == "200"]
        if not data:
            raise ValueError(f"No frontier points for {cell}")
        first = data[0]
        axis.set_title(f"{float(first['mb']):g} MB, {first['fps']} fps, {first['trigger']}, W = 200 ms")
        for label, options, color, marker in groups:
            points = [r for r in data if r["policy"] in options]
            label_status = "0" if any(r[dominance] == "0" for r in points) else "1"
            for dominated in ("1", "0"):
                subset = [r for r in points if r[dominance] == dominated]
                if not subset:
                    continue
                axis.scatter([float(r[x_metric]) / x_scale for r in subset],
                             [float(r["loss"]) for r in subset],
                             s=[32 + 2*float(r["overlap_ms"]) for r in subset], color=color,
                             alpha=.2 if dominated == "1" else .85, marker=marker,
                             label=label if dominated == label_status else None, zorder=3 if dominated == "0" else 2)
        axis.set_xlabel("Best-effort delivered (MB / cutover)" if best_effort else
                        "Competitor loss vs. control at fixed trigger (pp)")
        axis.set_ylabel("Protected loss (frames / cutover)")
        if axis.get_xlim()[0] <= 0 <= axis.get_xlim()[1]:
            axis.axvline(0, color="0.65", lw=.8)
        axis.grid(alpha=.18)
        axis.legend(frameon=False, fontsize=8)
    fig.supxlabel("Marker area increases with duplicate-render overlap. Pale points are dominated.", fontsize=9)
    fig.savefig(path, dpi=170)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scored", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--also", type=Path, action="append", default=[])
    parser.add_argument("--mechanisms", action="store_true")
    parser.add_argument("--plot", action="store_true")
    parser.add_argument("--frontier-cell", action="append", default=[])
    parser.add_argument("--be-frontier-cell", action="append", default=[])
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    sources = (args.scored, *args.also)
    rows = [row for source in sources for row in read(source / "contrasts.csv")]
    identities = {(r["cell"], r["clock"], r["window_ms"], r["method"], r["baseline"]) for r in rows}
    if len(identities) != len(rows):
        raise ValueError("The included summaries contain overlapping contrasts")
    datasets = {"regions": verdict(rows), "b3_wins": compare_b3(rows)}
    if args.mechanisms:
        points = alignment(rows)
        binned = alignment_binned(points)
        summaries = [row for source in sources for row in read(source / "summary.csv")]
        datasets.update(alignment=points, alignment_binned=binned, dirty_pairs=dirty_pairs(rows),
                        mobility=mobility(summaries))
        if args.plot:
            plot_alignment(points, binned, args.out / "alignment.png")
    for name, result in datasets.items():
        write(args.out / f"{name}.csv", result)
        print(f"{name}={len(result)}")
    if args.frontier_cell or args.be_frontier_cell:
        frontier = [row for source in sources for row in read(source / "frontier.csv")]
        if args.frontier_cell:
            plot_frontier(frontier, args.frontier_cell, args.out / "competition_frontier.png")
        if args.be_frontier_cell:
            plot_frontier(frontier, args.be_frontier_cell, args.out / "competition_frontier_be.png", best_effort=True)


if __name__ == "__main__":
    main()

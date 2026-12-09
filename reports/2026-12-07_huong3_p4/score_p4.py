"""Aggregate locked raw outputs and generate the requested plots."""
import csv
import itertools
import json
from collections import Counter, defaultdict
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullFormatter

from core import DESIGN, ROOT, approved, read_jsonl, verify

ARMS = ("dp", "edge", "ran", "joint", "full")
SPLITS = tuple(f"{e}/{r}" for e, r in DESIGN["p4_splits"])
PRIMARY = "/".join(map(str, DESIGN["primary_split"]))
AXES = ("alignment_slots", "deadline_slots", "clock_radius", "outage_slots",
        "burst_slots", "outage_floor", "backlog")


def paired(rows, split, a, b):
    good = [r for r in rows if r["compliant"]]
    comparison = [(r["splits"][split]["values"][a]["approve"], r["splits"][split]["values"][b]["approve"])
                  for r in good]
    counts = Counter(comparison)
    return {"split": split, "a": a, "b": b, "compliant": len(good), "both": counts[True, True],
            "a_only": counts[True, False], "b_only": counts[False, True], "neither": counts[False, False]}


def stats(rows, split):
    good = [r for r in rows if r["compliant"]]
    bad = [r for r in rows if not r["compliant"]]
    options = {a: {"true": sum(r["splits"][split]["values"][a]["approve"] for r in good),
                   "false": sum(r["splits"][split]["values"][a]["approve"] for r in bad),
                   "mean_bound": mean(r["splits"][split]["values"][a]["bound"] for r in rows),
                   "mean_reduction_packets": mean(r["splits"][split]["values"]["dp"]["bound"]
                                                  - r["splits"][split]["values"][a]["bound"] for r in rows),
                   "bound_reduced": sum(r["splits"][split]["values"][a]["bound"]
                                        < r["splits"][split]["values"]["dp"]["bound"] for r in rows)}
               for a in ARMS}
    gain = options["joint"]["true"] - options["dp"]["true"]
    edge_gain = options["edge"]["true"] - options["dp"]["true"]
    ran_gain = options["ran"]["true"] - options["dp"]["true"]
    union = sum(any(r["splits"][split]["values"][a]["approve"] for a in ("edge", "ran")) for r in good)
    total_gap = options["full"]["true"] - options["dp"]["true"]
    return {"split": split, "bytes": rows[0]["splits"][split]["bytes"], "rows": len(rows),
            "compliant": len(good), "noncompliant": len(bad), "methods": options,
            "joint_gain": gain, "joint_gain_pp": 100 * gain / len(good) if good else None,
            "edge_gain": edge_gain, "ran_gain": ran_gain,
            "one_side_union_gain": union - options["dp"]["true"],
            "joint_only_over_union": options["joint"]["true"] - union,
            "full_gap_recovery": gain / total_gap if total_gap else None,
            "cut_pairs": sum(r["splits"][split]["counts"]["partitions"] for r in rows),
            "decoded_pairs": sum(r["splits"][split]["counts"]["decoded_pairs"] for r in rows)}


def summarize_frontier(rows):
    groups = defaultdict(list)
    for row in rows:
        deadline = row["deadline"] if row["panel"] == "larger" else "all"
        groups[row["panel"], deadline, row["budget"], row["kind"]].append(row)
    summary = []
    for (panel, d, budget, kind), group in groups.items():
        good = [r for r in group if r["compliant"]]
        bad = [r for r in group if not r["compliant"]]
        summary.append({"panel": panel, "deadline": d, "budget": budget, "kind": kind,
                        "spent": group[0]["spent"], "split": "/".join(map(str, group[0]["split"])),
                        "compliant": len(good), "noncompliant": len(bad),
                        "true": sum(r["approve"] for r in good), "false": sum(r["approve"] for r in bad),
                        "full": sum(r["full_approve"] for r in good)})
    return summary


def denom_stats(rows):
    return {"contracts": len(rows), "exact_ratio": sum(r["exact_ratio_approve"] for r in rows),
            "exact_count": sum(r["count_approve"] for r in rows),
            "full_certificate": sum(r["bound_approve"] for r in rows),
            "denominator_only_loss": sum(r["exact_ratio_approve"] and not r["count_approve"] for r in rows),
            "bound_only_loss": sum(r["count_approve"] and not r["bound_approve"] for r in rows)}


def plot_frontier(frontier):
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), layout="constrained")
    for ax, panel in zip(axes, ("P1", "larger"), strict=True):
        deadlines = ("all",) if panel == "P1" else (4, 8, 12)
        for d, color in zip(deadlines, ("#31598b", "#b65b37", "#228379")):
            group = sorted((r for r in frontier if (r["panel"], r["deadline"], r["kind"]) ==
                            (panel, d, "balanced")), key=lambda r: r["budget"])
            denominator = group[0]["compliant"]
            label = "All controlled deadlines" if d == "all" else f"{d} ms"
            ax.plot([r["budget"] for r in group], [100 * r["true"] / denominator for r in group],
                    ".-", color=color, label=label)
            ax.axhline(100 * group[0]["full"] / denominator, color=color, linestyle=":", alpha=.7)
        if panel == "larger":
            fixed = next(r for r in frontier if r["panel"] == panel and r["deadline"] == 8 and r["kind"] == "frozen_2_4")
            ax.scatter(64, 100 * fixed["true"] / fixed["compliant"], marker="D", color="#773a22", s=26,
                       label="Frozen 2/4 at 8 ms")
        ax.set(xscale="log", ylim=(-3, 101), xlabel="Budget cap (bytes)",
               ylabel="Compliant episodes certified (%)", title="Controlled FIFO" if panel == "P1" else "Larger FIFO")
        ax.set_xticks([52, 64, 96, 128, 256, 512], ["52", "64", "96", "128", "256", "512"])
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.grid(alpha=.2)
        ax.legend(loc="lower right", frameon=False, fontsize=8)
    fig.suptitle("Hybrid DP coverage across byte budgets. Dotted lines show full-input certificates.", fontsize=11)
    for suffix in ("pdf", "png"):
        fig.savefig(ROOT / f"budget_coverage.{suffix}", dpi=205)
    plt.close(fig)


def plot_map(rows):
    choices = ("3/2", "3/3", "2/4", "3/4")
    fig, axes = plt.subplots(2, 2, figsize=(10, 6), layout="constrained", sharex=True, sharey=True)
    matrices = {}
    for split in choices:
        table = []
        for d in (2, 3, 4):
            line = []
            for al in range(-3, 4):
                group = [r for r in rows if (r["deadline_slots"], r["alignment_slots"]) == (d, al)]
                status = stats(group, split)
                line.append((status["joint_gain"], status["compliant"], status["joint_gain_pp"]))
            table.append(line)
        matrices[split] = table
    maximum = max(pp or 0 for table in matrices.values() for line in table for _, _, pp in line)
    for ax, split in zip(axes.flat, choices, strict=True):
        table = matrices[split]
        data = np.array([[pp if pp is not None else np.nan for _, _, pp in line] for line in table])
        im = ax.imshow(data, cmap="Blues", vmin=0, vmax=max(1, maximum), interpolation="none", aspect="auto")
        for y, line in enumerate(table):
            for x, (new, n, pp) in enumerate(line):
                color = "white" if pp is not None and pp > max(1, maximum) * .55 else "#263448"
                ax.text(x, y, f"{new}/{n}" if n else "–", ha="center", va="center", color=color, fontsize=8)
        ax.set(xticks=range(7), xticklabels=list(range(-3, 4)), yticks=range(3), yticklabels=(2, 3, 4),
               title=f"Edge/RAN {split}", xlabel="Burst onset relative to outage (ms)", ylabel="Deadline (ms)")
    fig.colorbar(im, ax=axes, shrink=.75, label="Joint − DP coverage (percentage points)")
    fig.suptitle("Additional approvals from jointly choosing cut locations, with compliant denominators", fontsize=11)
    for suffix in ("pdf", "png"):
        fig.savefig(ROOT / f"segmentation_regimes.{suffix}", dpi=210)
    plt.close(fig)


def export_csv(name, data):
    with (ROOT / name).open("x", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)


def main():
    for lock in ("design.sha256", "source.sha256", "input.sha256", "raw.sha256"):
        verify(lock)
    assert (ROOT / "audit.json").is_file()
    seg = read_jsonl(ROOT / "segmentation.jsonl")
    den = read_jsonl(ROOT / "denominator.jsonl")
    frontier = summarize_frontier(read_jsonl(ROOT / "frontier.jsonl"))
    overall = [stats(seg, split) for split in SPLITS]
    primary = next(r for r in overall if r["split"] == PRIMARY)
    pairs = [paired(seg, split, a, b) for split in SPLITS for a, b in itertools.combinations(ARMS, 2)]
    assert all(not x["false"] for row in overall for x in row["methods"].values())
    assert all(not x["false"] for x in frontier)
    slices = [{"axis": axis, "level": level,
               **{key: value for key, value in stats([r for r in seg if r[axis] == level], split).items()
                  if key in ("rows", "compliant", "joint_gain", "joint_gain_pp", "edge_gain", "ran_gain")}, "split": split}
              for axis in AXES for level in sorted({r[axis] for r in seg}) for split in SPLITS]
    gains = [r for r in seg if r["compliant"] and
             r["splits"][PRIMARY]["values"]["joint"]["approve"] and
             not r["splits"][PRIMARY]["values"]["dp"]["approve"]]
    rule = DESIGN["decision_rule"]
    max_gain = max(r["joint_gain_pp"] for r in overall)
    deadline_levels = len({r["deadline_slots"] for r in gains})
    if primary["joint_gain_pp"] >= rule["go_gain_pp_primary"] and deadline_levels >= rule["go_min_rescued_deadline_levels"]:
        verdict = "GO"
    elif max_gain < rule["stop_max_gain_pp_all_splits_exclusive"]:
        verdict = "STOP"
    else:
        verdict = "NARROW"
    nmin_table = [dict(n_min=n, **denom_stats([r for r in den if r["n_min"] == n])) for n in DESIGN["denominator"]["n_min"]]
    witness_den = next((r for r in den if r["exact_ratio_approve"] and not r["count_approve"]), None)
    scope = defaultdict(list)
    for row in overall:
        scope[row["bytes"]].append(row)
    fixed = []
    for budget, group in scope.items():
        baseline = max(group, key=lambda r: r["methods"]["dp"]["true"])
        fixed.append({"bytes": budget, "split": baseline["split"], "dp": baseline["methods"]["dp"]["true"],
                      "joint_same_split": baseline["methods"]["joint"]["true"],
                      "best_joint": max(r["methods"]["joint"]["true"] for r in group), "same_full": baseline["methods"]["full"]["true"]})
    local = [entry for r in seg for entry in r["splits"][PRIMARY]["trace"]["one_packet_service_refinement"]]
    offset_changes = partition_changes = 0
    for row in gains:
        trace = row["splits"][PRIMARY]["trace"]
        a, b = trace["dp"], trace["joint"]
        offset_changes += a["worst_offsets"] != b["worst_offsets"]
        if a["worst_offsets"][0] == b["worst_offsets"][0]:
            j = a["worst_offsets"][0]
            sa, sb = (next(x for x in v["offsets"] if x["j"] == j) for v in (a, b))
            partition_changes += [x[:2] for x in sa["partition"]] != [x[:2] for x in sb["partition"]]
    summary = {"verdict": verdict, "design_mode": DESIGN["mode"], "splits": overall, "best_fixed": fixed,
               "frontier": frontier, "denominator": denom_stats(den), "denominator_by_n_min": nmin_table,
               "denominator_witness": witness_den, "primary_rescued_ids": [r["id"] for r in gains],
               "primary_rescued_worst_offset_set_changes": offset_changes,
               "primary_rescued_same_first_offset_partition_changes": partition_changes,
               "critical_slot_refinements": {"checked": len(local), "reduced": sum(r[1] > 0 for r in local),
                                             "max_reduction_packets": max((r[1] for r in local), default=0)},
               "cut_pairs": sum(r["cut_pairs"] for r in overall),
               "decoded_pairs": sum(r["decoded_pairs"] for r in overall)}
    with (ROOT / "summary.json").open("x") as output:
        json.dump(summary, output, indent=2)
        output.write("\n")
    export_csv("paired.csv", pairs)
    export_csv("regime_slices.csv", slices)
    export_csv("budget_coverage.csv", frontier)
    export_csv("denominator_by_nmin.csv", nmin_table)
    plot_frontier(frontier)
    plot_map(seg)
    print(verdict, "primary coverage gain in percentage points", primary["joint_gain_pp"], "maximum", max_gain)


if __name__ == "__main__":
    main()

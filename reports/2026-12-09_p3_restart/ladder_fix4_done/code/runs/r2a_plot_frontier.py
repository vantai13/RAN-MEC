"""Plot held-out protected versus rival outcomes for the slot operating points."""

import argparse
from collections import defaultdict
import csv
from math import ceil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("source", type=Path)
    cli.add_argument("destination", type=Path)
    args = cli.parse_args()
    cases = defaultdict(list)
    with args.source.open(newline="") as stream:
        for r in csv.DictReader(stream):
            if r["window_ms"] == "200":
                cases[r["cell"]].append(r)
    if not cases:
        raise ValueError("No W200 slot operating points")
    columns = min(3, len(cases))
    rows = ceil(len(cases)/columns)
    fig, axes = plt.subplots(rows, columns, squeeze=False, figsize=(4.15*columns, 3.15*rows), layout="constrained")
    for ax, (k, group) in zip(axes.flat, cases.items()):
        names = k.split("_")
        n = group[0]["n"]
        ax.set_title(f"{names[6].upper()}, {names[0]} MB · {names[5]} km/h · n={n}\n"
                     f"X={names[4]} ms, radio interruption={names[13]} ms", fontsize=9)
        max_copy = max(float(r["copied_mb"]) for r in group) or 1
        for r in group:
            base = r["arm"].startswith("B") and r["arm"] not in ("B3A", "B3S")
            method = r["arm"].startswith("M")
            color = "#36577b" if base else "#be5026" if method else "#447657"
            marker = "o" if base else "^" if method else "s"
            alpha = .9 if r["on_frontier"] == "1" else .29
            ax.scatter(float(r["competitor_pp"]), float(r["protected_gain"]), color=color,
                       marker=marker, alpha=alpha, s=22+18*float(r["copied_mb"])/max_copy, linewidth=.3,
                       edgecolors="black" if int(r["rlf"]) else "none")
        ax.axvline(-1, color="#8b8b8b", lw=.75, ls="--")
        ax.axhline(.5, color="#8b8b8b", lw=.75, ls="--")
        ax.axhline(0, color="#bbbbbb", lw=.65)
        ax.grid(alpha=.2)
        ax.set_xlabel("XR rival change (percentage points)", fontsize=8)
        ax.set_ylabel("Protected gain (frames / cutover)", fontsize=8)
        ax.tick_params(labelsize=8)
    for ax in list(axes.flat)[len(cases):]:
        ax.set_axis_off()
    handles = [Line2D([], [], color=c, marker=m, linestyle="none", label=label)
               for c, m, label in (("#36577b", "o", "B0–B3"), ("#447657", "s", "B3A/B3S"),
                                   ("#be5026", "^", "M1/M2 and reformulations"))]
    fig.legend(handles=handles, loc="outside lower center", ncol=3, frameon=False)
    fig.suptitle("R2A slot model, fixed release cohort with W = 200 ms", fontsize=13)
    fig.savefig(args.destination, dpi=165, metadata={"Author": "Doan Van Tai"})


if __name__ == "__main__":
    main()

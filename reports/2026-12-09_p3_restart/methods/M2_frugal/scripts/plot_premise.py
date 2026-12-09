"""Plot each saved cell's Fig. 9 weighted frontier against all three costs."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt


AXES = (("inter_edge_mb", "Inter-edge MB / HO"), ("wrong_mb", "Wrong-target MB / HO"),
        ("blocking_ms", "Blocking ms / HO"))


def draw(source, output):
    points = defaultdict(list)
    with source.open(newline="") as csv_file:
        for row in csv.DictReader(csv_file):
            points[row["cell"], row["split"], int(row["window_ms"]), row["axis"]].append(row)
    cells = sorted({key[0] for key in points})
    splits = sorted({key[1] for key in points})
    with PdfPages(output, metadata={"Title": "M2 Frugal • Pilot v5b ranked frontiers"}) as pdf:
        for cell in cells:
            for split in splits:
                fig, axes = plt.subplots(2, 3, figsize=(10.6, 5.3), layout="constrained")
                for i, window in enumerate((100, 200)):
                    for j, (field, axis_label) in enumerate(AXES):
                        ax = axes[i, j]
                        rows = points[cell, split, window, field]
                        t = next(row for row in rows if row["key"] == "T")
                        configs = [row for row in rows if row["key"] != "T"]
                        frontier = sorted({(float(row[field]), float(row["met"]))
                                           for row in configs if row["pareto"] == "True"})
                        ax.scatter([float(row[field]) for row in configs],
                                   [float(row["met"]) for row in configs],
                                   s=10, color="#6b7280", alpha=.45, label="Ranked options")
                        ax.plot(*zip(*frontier, strict=True), ".-", color="#176b6d", linewidth=1,
                                markersize=5, label="Pareto")
                        ax.scatter(float(t[field]), float(t["met"]), s=34, marker="D",
                                   color="#bf4126", label="T", zorder=3)
                        ax.set(xlabel=axis_label, ylabel=f"W{window} frames / HO" if j == 0 else "")
                        ax.grid(alpha=.15)
                axes[0, 0].legend(loc="best", frameon=False, fontsize=8)
                split_label = {"pilot": "Pilot 88100–88101", "train_cv": "Train LOSO 18000–18009"}[split]
                fig.suptitle(f"{cell}\n{split_label}, {t['handovers']} HO")
                pdf.savefig(fig)
                plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("frontier", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    draw(args.frontier, args.output)

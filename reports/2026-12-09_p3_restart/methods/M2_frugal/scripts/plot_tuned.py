"""Plot the symmetrically tuned W200 points over the eight lambda values."""

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def draw(summary, output):
    with summary.open(newline="") as source:
        rows = list(csv.DictReader(source))
    fig, axes = plt.subplots(2, 2, figsize=(8.5, 6), layout="constrained")
    styles = (("T_lambda", "Tλ", "#176b6d", "o"), ("M2", "M2", "#bf4126", "^"))
    for i, split in enumerate(("train_cv", "explore")):
        for j, scope in enumerate(("main_carmap", "sensitivity")):
            ax = axes[i, j]
            points = [r for r in rows if (r["scope"], r["split"], r["window_ms"]) == (scope, split, "200")]
            reference = next(r for r in points if r["policy"] == "T" and r["penalty"] == "0")
            ax.axhline(float(reference["met"]) - .5, color="#899398", linewidth=1,
                       linestyle="--", label="T − 0.5")
            for policy, legend, color, marker in styles:
                line = sorted((r for r in points if r["policy"] == policy), key=lambda r: float(r["penalty"]))
                xs, ys = ([float(r[key]) for r in line] for key in ("inter_edge_mb", "met"))
                ax.plot(xs, ys, color=color, marker=marker, linewidth=1, markersize=5, label=legend)
                ax.annotate("λ=8", (xs[-1], ys[-1]), xytext=(5, -2), textcoords="offset points",
                            color=color, fontsize=8)
            ax.scatter(float(reference["inter_edge_mb"]), float(reference["met"]),
                       color="#21262a", marker="D", s=24, label="T", zorder=3)
            title = "CarMap main" if scope == "main_carmap" else "Sensitivity"
            seed = "train LOSO" if split == "train_cv" else "explore"
            ax.set(title=f"{title}, {seed} ({reference['handovers']} HO)",
                   xlabel="Inter-edge MB / HO", ylabel="W200 frames / HO")
            ax.grid(alpha=.15)
    axes[0, 1].legend(frameon=False, loc="best", fontsize=8)
    fig.savefig(output)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    draw(args.summary, args.output)

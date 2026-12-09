"""Regenerate manuscript figure and its data provenance from result artifacts."""

import hashlib
import json
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt


PAPER = Path(__file__).resolve().parent
DATA = PAPER.parent / "brainstorm_idea/r2/reports/2026-12-07_huong3_long_paper"
SOURCES = ("holdout_summary.json", "holdout_allocation.jsonl")


def main():
    rows = json.loads((DATA / SOURCES[0]).read_text())
    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.3), layout="constrained")
    styles = {
        "slot": ("Adaptive peaks", "#8d7200", "v"),
        "segment": ("Segment totals", "#555555", "D"),
        "bucket": ("Multiple buckets", "#0072b2", "o"),
        "hybrid": ("Hybrid", "#bd5017", "s"),
        "full": ("Full predictive input", "#111111", "^"),
    }
    plotted = {}
    for method, (label, color, marker) in styles.items():
        selected = sorted((r for r in rows if r["group"] == "all" and r["method"] == method and r["deadline"] == 8),
                          key=lambda r: r["budget"])
        plotted[method] = [[r["budget"], r["approval_percent"]] for r in selected]
        axes[0].plot([r["budget"] for r in selected], [r["approval_percent"] for r in selected],
                     marker=marker, color=color, label=label, linestyle="--" if method == "full" else "-")
    axes[0].set(title="(a) Symmetric record allocations", xlabel="Total budget (bytes)", ylabel="Safe episodes certified (%)",
                xticks=(64, 80, 96), ylim=(0, 100))
    axes[0].grid(axis="y", linewidth=0.4, alpha=0.35)
    axes[0].legend(frameon=False, fontsize=7, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.23))
    groups = ("aligned", "short_burst", "service_lag", "oscillation")
    counts = defaultdict(lambda: [0, 0])
    for line in (DATA / SOURCES[1]).read_text().splitlines():
        row = json.loads(line)
        count = counts[row["family"], row["method"]]
        count[0] += row["safe"] * row["approve"]
        count[1] += row["safe"]
    for index, method in enumerate(("bucket", "hybrid")):
        label, color, _ = styles[method]
        axes[1].bar([i + (index - 0.5) * 0.35 for i in range(len(groups))],
                    [100 * counts[g, method][0] / counts[g, method][1] for g in groups],
                    width=0.34, label=label, color=color, alpha=0.9)
    axes[1].set(title="(b) Frozen split at 64 bytes", ylabel="Safe episodes certified (%)", ylim=(0, 100),
                xticks=range(len(groups)), xticklabels=("Aligned", "Short\nburst", "Service\nlag", "Oscillation"))
    axes[1].grid(axis="y", linewidth=0.4, alpha=0.35)
    axes[1].legend(frameon=False, fontsize=7, ncol=2, loc="upper center", bbox_to_anchor=(0.5, -0.23))
    fig.savefig(PAPER / "coverage.pdf")
    fig.savefig(PAPER / "coverage.png", dpi=180)
    hashes = {p: hashlib.sha256((DATA / p).read_bytes()).hexdigest() for p in SOURCES}
    sidecar = {"source_sha256": hashes, "symmetric": plotted,
               "frozen": {"/".join(k): val for k, val in counts.items()}}
    (PAPER / "coverage.json").write_text(json.dumps(sidecar, indent=2) + "\n")


if __name__ == "__main__":
    main()

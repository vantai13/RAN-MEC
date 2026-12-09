"""Plot per-recovery outcomes and a near-reversal using the audited P7 panel."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from run import ROOT


def main():
    diag = json.loads((ROOT / "diagnostic.json").read_text())
    shapes = ("fast_decay", "slow_ramp", "two_pulses")
    labels = ("Fast decay", "Slow ramp", "Two pulses")
    configs = ((-0.19, "edge_only", "#2166ac", "Edge-only approval"),
               (0.19, "ran_only", "#b35806", "RAN-only approval"))
    plt.rcParams.update({"font.size": 8.5, "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(7.05, 2.6), layout="constrained")
    ax = axes[0]
    for offset, series, color, label in configs:
        counts = [diag["by_recovery"][shape][series] for shape in shapes]
        den = [diag["by_recovery"][shape]["compliant"] for shape in shapes]
        positions = [i + offset for i in range(len(shapes))]
        bars = ax.bar(positions, [100 * n / d for n, d in zip(counts, den, strict=True)], width=.33,
                      color=color, label=label)
        ax.bar_label(bars, labels=[f"{n}/{d}" for n, d in zip(counts, den, strict=True)], fontsize=6.5, padding=2)
    ax.set(xticks=range(3), xticklabels=labels, ylim=(0, 58),
           ylabel="Share of compliant episodes (%)", title="(a) Exclusive approvals by recovery shape")
    ax.legend(frameon=False, fontsize=7)
    ax.grid(axis="y", alpha=.2)

    ax = axes[1]
    group = next(g for g in diag["three_compliant_rank_reversals"] if g[0]["group"] == 447)
    xs = [r["shift_ms"] for r in group]
    ax.axhline(1, color="#52565c", ls=":", lw=1, label="One-packet threshold")
    ax.plot(xs, [r["edge_bound"] for r in group], color=configs[0][2], marker="s", ms=3.5,
            label="4 Edge / 3 RAN")
    ax.plot(xs, [r["ran_bound"] for r in group], color=configs[1][2], marker="o", ms=3.5,
            label="3 Edge / 4 RAN")
    ax.set(xlabel="Burst onset relative to outage (ms)", ylabel="Certified late-packet bound",
           title="(b) Bound reversal in one matched group", xticks=xs, yticks=[0, 1, 2, 3], ylim=(-.1, 4.1))
    ax.legend(frameon=False, fontsize=7, loc="upper right")
    ax.grid(axis="y", alpha=.2)
    fig.savefig(ROOT / "generalization.pdf")
    fig.savefig(ROOT / "generalization.png", dpi=220)


if __name__ == "__main__":
    main()

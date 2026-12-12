"""Plot the two baseline 64 s diagnostics from R4's per-second aggregates."""
import csv
from pathlib import Path

import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent


def main():
    with (ROOT / "flip_profile.csv").open() as source:
        rows = [r for r in csv.DictReader(source) if r["variant"] == "base64"]
    fig, axes = plt.subplots(2, 1, sharex=True, sharey=True, figsize=(8.6, 5.4),
                             layout="constrained")
    for ax, case in zip(axes, ("S0599", "S0959"), strict=True):
        ax.axvspan(1, 5, color="#e7e9ed", label="4 giây đầu của cohort", linewidth=0)
        for mbps, color in (("4", "#006b9b"), ("8", "#b14e18")):
            data = [r for r in rows if r["id"] == case and r["mbps"] == mbps]
            time = [int(r["app_second"]) for r in data]
            assert time == list(range(1, 65))
            fps = [float(r["ontime_fps"]) for r in data]
            ax.stairs(fps, [*time, 65], baseline=None, color=color, linewidth=1.65,
                      label=f"{mbps} Mbps")
        ax.set_title(case, loc="left", fontweight="bold", fontsize=11)
        ax.grid(axis="y", alpha=.22)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].legend(loc="upper right", frameon=False, ncol=3, fontsize=8.7)
    axes[1].set_xlim(1, 65)
    axes[1].set_ylim(0, None)
    axes[1].set_xticks([1, 8, 16, 24, 32, 40, 48, 56, 64])
    axes[1].set_xlabel("Giây kể từ khi ứng dụng bắt đầu phát")
    fig.supylabel("Frame đúng hạn mỗi giây")
    fig.savefig(ROOT / "flip_profile.png", dpi=170)


if __name__ == "__main__":
    main()

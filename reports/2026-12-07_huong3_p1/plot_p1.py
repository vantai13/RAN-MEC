"""Draw the saved temporal-alignment and record-value diagnostics."""

import json
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
BLUE, ORANGE, GREEN = "#305f8d", "#ad4f25", "#28725c"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
    "axes.spines.right": False, "pdf.fonttype": 42, "axes.axisbelow": True,
})


def alignment():
    summary = json.loads((ROOT / "summary.json").read_text())
    raw = [json.loads(line) for line in (ROOT / "raw.jsonl").read_text().splitlines()]
    diag = [json.loads(line) for line in (ROOT / "diagnostic_68b.jsonl").read_text().splitlines()]
    groups = defaultdict(list)
    factors = ("burst_slots", "outage_slots", "outage_floor", "deadline_slots", "backlog", "clock_radius")
    for r, s in zip(raw, diag, strict=True):
        assert r["id"] == s["id"]
        groups[tuple(r[k] for k in factors)].append((r, s))
    candidates = [g for g in groups.values()
                  if {tuple(s["approved"]) for r, s in g if s["safe"]} >= {(True, False), (False, True)}]
    assert len(candidates) == 1
    witness = candidates[0]
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.9), layout="constrained")
    offsets = list(range(-3, 4))
    for d, color, marker in ((2, BLUE, "o"), (3, ORANGE, "s"), (4, GREEN, "^")):
        y = [summary["alignment"]["chart"][f"{d}/{a}"]["miss_pct"] for a in offsets]
        axes[0].plot(offsets, y, color=color, marker=marker, label=f"Deadline {d} ms")
    axes[0].axhline(5, color="#68737c", linestyle="--", linewidth=1, label="Mục tiêu 5%")
    axes[0].set(ylabel="Tỷ lệ trễ trung bình (%)", title="A. Các nhóm ghép cặp")
    axes[0].legend(frameon=False, loc="upper left", fontsize=8)
    for i, label, color, marker in ((0, "4 Edge / 3 RAN", BLUE, "o"), (1, "3 Edge / 4 RAN", ORANGE, "s")):
        axes[1].plot([r["alignment_slots"] for r, s in witness],
                     [r["compact"]["3/3"]["bound"] - s["fine_margins"][i] for r, s in witness],
                     color=color, marker=marker, markersize=5, label=label)
    axes[1].axhline(1, color="#68737c", linestyle="--", linewidth=1, label="Ngưỡng duyệt")
    axes[1].set(ylabel="Cận số gói trễ", title="B. Nhóm đổi bên được duyệt ở 68 byte", yticks=(0, 1, 2, 3, 4, 5, 6))
    axes[1].legend(frameon=False, loc="upper left", fontsize=7.9)
    for ax in axes:
        ax.set(xlabel="Burst bắt đầu so với outage (ms)", xticks=offsets)
        ax.grid(axis="y", linewidth=.45, color="#d9e0e4")
    fig.savefig(ROOT / "alignment.pdf")


if __name__ == "__main__":
    alignment()

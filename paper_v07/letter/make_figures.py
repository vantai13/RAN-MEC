"""Recreate the letter figures and verify its numerical statements."""

import hashlib
import json
import re
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
REPORTS = ROOT.parent.parent / "brainstorm_idea" / "r2" / "reports"
QUEUE = REPORTS / "2026-12-07_huong3_long_paper"
RADIO = REPORTS / "2026-12-07_huong3_ran_validation"
DATA = {}
BLUE, ORANGE, GRAY = "#305f8d", "#ad4f25", "#5b6670"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "font.size": 7.2, "axes.linewidth": .65,
    "axes.spines.right": False, "axes.spines.top": False, "pdf.fonttype": 42,
})


def read(folder, name):
    path = folder / name
    raw = path.read_bytes()
    DATA[str(path.relative_to(REPORTS))] = hashlib.sha256(raw).hexdigest()
    return json.loads(raw)


def save(fig, name):
    for suffix in ("pdf", "eps"):
        fig.savefig(FIG / f"{name}.{suffix}")
    plt.close(fig)


def architecture():
    fig = plt.figure(figsize=(3.35, 1.03))
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 1), ylim=(0, 1))
    ax.set_axis_off()

    def node(x, y, w, h, label, edge, fill):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.024",
                                    edgecolor=edge, facecolor=fill, linewidth=.8))
        ax.text(x + w * .5, y + h * .5, label, ha="center", va="center")

    def arrow(x1, y1, x2, y2, color):
        ax.annotate("", (x2, y2), (x1, y1), arrowprops={"arrowstyle": "-|>", "color": color, "lw": .85})

    node(.03, .64, .25, .29, "Edge twins\nArrival bounds", BLUE, "#edf3f8")
    node(.72, .64, .25, .29, "RAN twin\nService floor", ORANGE, "#faefe9")
    node(.35, .08, .30, .34, "Deadline verifier\nApprove or abstain", GRAY, "#f1f3f4")
    ax.text(.5, .81, "Known cutover\nand deadline", ha="center", va="center", fontsize=7)
    arrow(.17, .64, .35, .37, BLUE)
    arrow(.83, .64, .65, .37, ORANGE)
    arrow(.5, .62, .5, .43, GRAY)
    save(fig, "system")


def admission(split, by_method, full):
    names = ("Adaptive peaks", "Multiple buckets", "Hybrid", "Full predictive")
    values = [by_method[m]["true_approve"] for m in ("slot", "bucket", "hybrid")] + [full["true_approve"]]
    fig, ax = plt.subplots(figsize=(3.35, 1.47), layout="constrained")
    y = list(range(len(names)))
    bars = ax.barh(y, values, height=.58, color=[GRAY, BLUE, ORANGE, "#ffffff"],
                   edgecolor=[GRAY, BLUE, ORANGE, GRAY], linewidth=.75)
    bars[-1].set_hatch("///")
    ax.set(xlim=(0, 550), xlabel=f"Certified among {split} compliant episodes", yticks=y,
           yticklabels=names, xticks=(0, 100, 200, 300, 400, 500))
    ax.invert_yaxis()
    ax.tick_params(axis="y", length=0)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#d6dbe0", linewidth=.45)
    for i, count in enumerate(values):
        ax.text(count + 9, i, str(count), va="center", fontsize=7.5)
    save(fig, "admission")


def service(epa, eva):
    widths = ["1", "4", "8", "12"]
    fig, ax = plt.subplots(figsize=(3.35, 1.90), layout="constrained")
    for data, label, color, marker in ((epa, "EPA", BLUE, "o"), (eva, "EVA", ORANGE, "s")):
        retained = [100 * data[w]["reserved_share_of_probe"] for w in widths]
        violations = [100 * data[w]["empirical_floor_violations"] / data[w]["episodes"] for w in widths]
        ax.plot(list(map(int, widths)), retained, marker=marker, color=color, lw=1.05, ms=3, label=f"{label} payload")
        ax.plot(list(map(int, widths)), violations, marker=marker, color=color, linestyle="--",
                markerfacecolor="white", lw=.9, ms=3, label=f"{label} violations")
    ax.set(xlabel="Nominal block width (ms)", ylabel="Percentage (%)", ylim=(-3, 88),
           xticks=list(map(int, widths)), yticks=(0, 20, 40, 60, 80))
    ax.legend(loc="upper left", ncol=2, frameon=False, fontsize=6.4, handletextpad=.45,
              columnspacing=.75, borderaxespad=.3)
    ax.grid(axis="y", color="#d6dbe0", linewidth=.45)
    save(fig, "service")


def verify(draft, allocation, summary, epa, eva, tolerance):
    def row(b, d, method):
        return next(r for r in summary if r["group"] == "all" and (b, d, method) ==
                    (r["budget"], r["deadline"], r["method"]))

    entry = allocation["hybrid"]
    full = row(64, 8, "full")
    assert (entry["safe"], entry["unsafe"], entry["true_approve"]) == (550, 98, 322)
    assert allocation["bucket"]["true_approve"] == 309
    assert allocation["slot"]["true_approve"] == 38
    assert full["true_approve"] == 488
    assert all(r["false_approve"] == 0 for r in allocation.values())
    assert [row(64, 8, m)["true_approve"] for m in ("hybrid", "hybrid_pointwise")] == [281, 11]
    for b in (64, 80, 96):
        for d in (8, 12):
            assert row(b, d, "hybrid")["true_approve"] > row(b, d, "bucket")["true_approve"]
    for b in (80, 96):
        assert row(b, 4, "hybrid")["true_approve"] < row(b, 4, "bucket")["true_approve"]
    assert epa["service"]["1"]["zero_floor_episodes"] == 96
    assert epa["service"]["8"]["empirical_floor_violations"] == 7
    assert eva["service"]["8"]["empirical_floor_violations"] == 11
    assert eva["service"]["8"]["episodes"] == 60
    assert round(100 * epa["service"]["8"]["reserved_share_of_probe"], 1) == 33.0
    decisions = epa["decision"]
    assert (decisions["shadow_phase4"]["true_approve"], decisions["shadow_flat"]["true_approve"],
            decisions["goodput"]["true_approve"]) == (103, 103, 101)
    assert (decisions["shadow_phase4"]["false_approve"], decisions["shadow_flat"]["false_approve"],
            decisions["goodput"]["false_approve"]) == (10, 11, 7)
    assert decisions["shadow_phase4"]["unsafe"] == 137
    tol = {method: tolerance["results"]["8"][method]["tolerance"] for method in ("add_mean", "scaled_mask2")}
    assert [(r["probe_count"], round(100 * r["retained_share"], 1), r["episodes_violating_floor"])
            for r in tol.values()] == [(240, 32.9, 11), (240, 32.8, 14)]
    for key in ("322 of 550", "309", "certifies 488", "281 to 322", "281 to 11", r"33.0\%", "103 of 103"):
        assert key in draft, key
    abstract = draft.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
    words = len(re.findall(r"\b[A-Za-z0-9]+\b", abstract))
    assert 75 <= words <= 100, words
    print(f"PASS: all headline and sensitivity values, and {words}-word abstract counting hyphenated parts")
    payload = {"source_sha256": DATA, "safe": entry["safe"], "unsafe": entry["unsafe"],
               "equal_byte": allocation, "full": full, "epa_service": epa["service"], "eva_service": eva["service"],
               "epa_decisions": decisions, "tolerance": tol, "abstract_words": words}
    return payload


def main():
    draft = (ROOT / "main.tex").read_text(encoding="utf-8")
    allocation = {r["method"]: r for r in read(QUEUE, "holdout_allocation.json")}
    summary = read(QUEUE, "holdout_summary.json")
    epa = read(RADIO, "test_summary.json")
    eva = read(RADIO, "stress_summary.json")
    tolerance = read(RADIO, "v3_summary.json")
    calibration = read(RADIO, "calibration.json")
    assert len(calibration["unsafe_scores"]["shadow_phase4"]) == 95
    verified = verify(draft, allocation, summary, epa, eva, tolerance)
    architecture()
    admission(verified["safe"], allocation, verified["full"])
    service(verified["epa_service"], verified["eva_service"])
    (ROOT / "numbers.json").write_text(json.dumps(verified, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

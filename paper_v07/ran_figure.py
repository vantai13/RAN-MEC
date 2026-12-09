"""Plot service retained vs block duration and calibration stability."""

import hashlib
import json
from pathlib import Path

import matplotlib.pyplot as plt


PAPER = Path(__file__).resolve().parent
DATA = PAPER.parent / "brainstorm_idea/r2/reports/2026-12-07_huong3_ran_validation"
SOURCES = ("test_summary.json", "stress_summary.json", "v2_summary.json", "v3_summary.json")


def main():
    test, stress, v2, v3 = [json.loads((DATA / n).read_text()) for n in SOURCES]
    plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.25), layout="constrained")
    style = {"EPA retained": ("#006a9e", "o"), "EVA retained": ("#b65317", "s"),
             "EPA violations": ("#006a9e", "v"), "EVA violations": ("#b65317", "D")}
    bounds = {}
    for w in (1, 4, 8, 12):
        bounds[w] = {}
        for regime, data in (("EPA", test), ("EVA", stress)):
            r = data["service"][str(w)]
            bounds[w][regime + " retained"] = 100 * r["reserved_share_of_probe"]
            bounds[w][regime + " violations"] = 100 * r["empirical_floor_violations"] / r["episodes"]
    for name, (color, mark) in style.items():
        axes[0].plot(list(bounds), [r[name] for r in bounds.values()], color=color, marker=mark,
                     linestyle="-" if "retained" in name else ":", label=name)
    axes[0].set(title="(a) Resolution and channel transfer", xlabel="Nominal block width (ms)",
                ylabel="Retained delivery or episodes (%)", xticks=[1, 4, 8, 12], ylim=(0, 90))
    axes[0].legend(ncols=2, loc="upper center", bbox_to_anchor=(0.5, -0.22), frameon=False, fontsize=7)
    trials = [
        ("V2 additive", v2["results"]["8"]["add_mean"]),
        ("V2 scaled", v2["results"]["8"]["scaled_mask2"]),
        ("V3 additive, marginal", v3["results"]["8"]["add_mean"]["marginal"]),
        ("V3 scaled, marginal", v3["results"]["8"]["scaled_mask2"]["marginal"]),
        ("V3 additive, tolerance", v3["results"]["8"]["add_mean"]["tolerance"]),
        ("V3 scaled, tolerance", v3["results"]["8"]["scaled_mask2"]["tolerance"]),
    ]
    for index, (label, record) in enumerate(trials):
        color = "#006a9e" if "additive" in label else "#b65317"
        marker = "^" if "tolerance" in label else "o" if "marginal" in label else "s"
        x = 100 * record["observed_violation_rate"]
        y = 100 * record["retained_share"]
        axes[1].scatter(x, y, color=color, marker=marker, s=30)
    axes[1].set(title="(b) Independent probe panels at 8 ms", xlabel="Episodes violating reserve (%)",
                ylabel="Retained delivery (%)", ylim=(0, 90))
    axes[1].axvline(10, color="black", linestyle="--", linewidth=.6)
    legend = [plt.Line2D([0], [0], linestyle="", marker=m, color=c, label=name) for m, c, name in (
        ("o", "#006a9e", "Additive"), ("o", "#b65317", "Scaled"), ("s", "#555555", "V2 marginal"),
        ("o", "#555555", "V3 marginal"), ("^", "#555555", "V3 tolerance"))]
    axes[1].legend(handles=legend, ncols=2, loc="upper center", bbox_to_anchor=(0.5, -0.22), frameon=False, fontsize=7)
    for ax in axes:
        ax.grid(axis="y", alpha=.3, linewidth=.45)
    fig.savefig(PAPER / "ran_validation_figure.pdf")
    fig.savefig(PAPER / "ran_validation_figure.png", dpi=175)
    hashes = {n: hashlib.sha256((DATA / n).read_bytes()).hexdigest() for n in SOURCES}
    (PAPER / "ran_validation_figure.json").write_text(json.dumps({"source_sha256": hashes, "bounds": bounds,
                                                                "trials": trials}, indent=2) + "\n")


if __name__ == "__main__":
    main()

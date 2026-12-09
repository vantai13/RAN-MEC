"""Draw the controlled panel and check the new manuscript numbers."""

import hashlib
import json
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
P1 = ROOT.parent.parent / "brainstorm_idea/r2/reports/2026-12-07_huong3_p1"
INPUTS = ("summary.json", "raw.jsonl", "diagnostic_68b.json", "diagnostic_68b.jsonl")
SHA = {}


def load(name, jsonl=False):
    raw = (P1 / name).read_bytes()
    SHA[name] = hashlib.sha256(raw).hexdigest()
    return [json.loads(line) for line in raw.splitlines()] if jsonl else json.loads(raw)


def main():
    summary = load("summary.json")
    diag = load("diagnostic_68b.json")
    raw = load("raw.jsonl", jsonl=True)
    follow = load("diagnostic_68b.jsonl", jsonl=True)
    assert SHA["raw.jsonl"] == (P1 / "raw.sha256").read_text().split()[0]
    assert len(raw) == len(follow) == summary["oracle_independent_rows"] == 672
    assert summary["oracle_exact_trace_shift_cases"] == 373632
    assert summary["decision_funnel"] == dict(realized=540, exact_robust_ratio=520,
                                              robust_count_div_n_min=520, uncompressed=520, symmetric_64=450)
    assert summary["count_decomposition"]["compliant"]["positive_steps"] == [76, 0, 102]
    assert summary["marginal"]["all"]["winner"] == {"RAN": 658, "Tie": 14}
    assert diag["winner"] == {"RAN": 188, "Edge": 25, "Tie": 459}
    assert diag["approve_4_3_3_4"] == [476, 506] and diag["offline_union"] == 516
    assert all(v == 0 for v in diag["negative_margins"])
    assert summary["alignment"]["groups"] == 96
    assert (summary["alignment"]["miss_changes"], summary["alignment"]["compliance_changes"],
            diag["both_winners_across_alignment"]) == (32, 8, 4)
    assert [summary["opportunity"][str(b)]["gap"] for b in (60, 64)] == [0, 12]
    assert summary["opportunity"]["64"]["by_split"]["2/4"] == 476
    assert summary["opportunity"]["64"]["offline_union"] == 488
    assert (diag["mean_floor_slack"], diag["gap"]) == ([14, 4, 0], 10)
    assert [summary["rescue_bins"][k]["rescued"] for k in ("true_headroom_<2.5pp", "true_headroom_≥2.5pp")] == [0, 336]
    assert [summary["rescue_bins"][k]["episodes"] for k in ("true_headroom_<2.5pp", "true_headroom_≥2.5pp")] == [44, 496]
    assert (summary["marginal"]["compliant"]["Edge"]["gained"],
            summary["marginal"]["compliant"]["RAN"]["gained"]) == (31, 336)

    factors = ("burst_slots", "outage_slots", "outage_floor", "deadline_slots", "backlog", "clock_radius")
    groups = defaultdict(list)
    for r, d in zip(raw, follow, strict=True):
        assert r["id"] == d["id"]
        groups[tuple(r[k] for k in factors)].append((r, d))
    witnesses = [g for g in groups.values()
                 if {tuple(d["approved"]) for r, d in g if d["safe"]} >= {(True, False), (False, True)}]
    assert len(witnesses) == 1
    witness = witnesses[0]
    pair = [(r, d) for r, d in witness if r["alignment_slots"] in (-3, 2)]
    assert [r["actual_misses"] for r, d in pair] == [1, 1]
    assert [r["eligible"] for r, d in pair] == [22, 22]
    assert [[r["compact"]["3/3"]["bound"] - v for v in d["fine_margins"]] for r, d in pair] == [[1, 3], [4, 1]]
    markers = {"2": round(summary["alignment"]["chart"]["2/0"]["miss_pct"], 2),
               "2-early": round(summary["alignment"]["chart"]["2/-3"]["miss_pct"], 2)}
    assert markers == {"2": 14.43, "2-early": 5.56}

    plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 8, "pdf.fonttype": 42,
                         "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True})
    fig, axs = plt.subplots(1, 2, figsize=(7.05, 2.12), layout="constrained")
    x = list(range(-3, 4))
    for d, color, marker in ((2, "#305f8d", "o"), (3, "#ad4f25", "s"), (4, "#28725c", "^")):
        vals = [summary["alignment"]["chart"][f"{d}/{a}"]["miss_pct"] for a in x]
        axs[0].plot(x, vals, color=color, marker=marker, ms=3.2, lw=1, label=f"{d}-ms deadline")
    axs[0].axhline(5, color="#68737c", ls="--", lw=.75, label="5% target")
    axs[0].set(ylabel="Mean realized late fraction (%)", title="(a) Matched timing sweep")
    for i, label, color, marker in ((0, "4 Edge / 3 RAN", "#305f8d", "o"),
                                     (1, "3 Edge / 4 RAN", "#ad4f25", "s")):
        vals = [r["compact"]["3/3"]["bound"] - d["fine_margins"][i] for r, d in witness]
        axs[1].plot(x, vals, color=color, marker=marker, ms=3.2, lw=1, label=label)
    axs[1].axhline(1, color="#68737c", ls="--", lw=.75, label="Approval threshold")
    axs[1].set(ylabel="Late-packet bound", title="(b) Approval reversal at 68 bytes", yticks=range(7))
    for ax in axs:
        ax.set(xlabel="Burst onset relative to outage (ms)", xticks=x)
        ax.grid(axis="y", color="#d9e0e4", lw=.4)
        ax.legend(loc="upper left", frameon=False, fontsize=7)
    fig.savefig(ROOT / "figures/p1_alignment.pdf")
    fig.savefig(ROOT / "figures/p1_alignment.eps")
    plt.close(fig)
    ledger = {"sha256": SHA, "decisions": summary["decision_funnel"], "groups": summary["alignment"]["groups"],
              "timing": {k: summary["alignment"][k] for k in ("miss_changes", "compliance_changes")},
              "opportunity": summary["opportunity"], "marginal": summary["marginal"]["all"],
              "finer_base": diag, "witness": [r["id"] for r, d in witness]}
    (ROOT / "p1_numbers.json").write_text(json.dumps(ledger, indent=2) + "\n")
    paper = (ROOT / "sections/p1_results.tex").read_text()
    for fragment in ("520/540", "450/540", "658", "459", "336/540", "488/540", "516/540",
                     "14.43", "5.56", "32 of 96", "188", "25", "31/540"):
        assert fragment in paper, fragment
    print("PASS P1 checksums, paired counts, oracle funnel, witness comparisons and manuscript anchors")


if __name__ == "__main__":
    main()

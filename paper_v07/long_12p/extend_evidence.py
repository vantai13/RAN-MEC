"""Recount the saved FIFO and LTE panels and render long-manuscript figures."""

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT.parent.parent / "brainstorm_idea/r2/reports"
QUEUE = REPORTS / "2026-12-07_huong3_long_paper"
RADIO = REPORTS / "2026-12-07_huong3_ran_validation"
sys.path[:0] = [str(ROOT.parent / "letter_full_r2"), str(QUEUE)]

import make_figures as base
import experiment_v2 as engine

FIG = ROOT / "figures"
base.FIG = FIG
BLUE, ORANGE, GRAY = base.BLUE, base.ORANGE, base.GRAY
SHA = {}


def read_bytes(folder, name):
    path = folder / name
    raw = path.read_bytes()
    SHA[str(path.relative_to(REPORTS))] = hashlib.sha256(raw).hexdigest()
    return raw


def read(folder, name):
    return json.loads(read_bytes(folder, name))


def read_rows(folder, name):
    return [json.loads(line) for line in read_bytes(folder, name).splitlines()]


def timeline():
    fig = plt.figure(figsize=(3.35, 1.90))
    ax = fig.add_axes((.04, .03, .92, .94), xlim=(0, 1), ylim=(0, 1))
    ax.set_axis_off()
    ax.text(.02, .94, "(a) Queue deadline", color=BLUE)
    for y, t, color, end in ((.76, "Eligible arrivals", BLUE, .67), (.55, "Available service", ORANGE, .94)):
        ax.plot((.05, end), (y, y), color=color, linewidth=1.4)
        ax.plot((.05, end), (y, y), "|", color=color, markersize=5)
        ax.text(.05, y + .035, t, color=color, va="bottom")
    ax.text(.66, .45, "Service tail", color=ORANGE)
    ax.annotate("", xy=(.67, .48), xytext=(.67, .76),
                arrowprops={"arrowstyle": "-", "linestyle": ":", "color": GRAY})
    ax.text(.02, .31, "(b) Socket-to-terminal deadline", color=BLUE)
    for x, label in ((.06, "Source\nsocket"), (.49, "Gateway\nand radio"), (.94, "Terminal\nsocket")):
        ax.plot(x, .19, "o", color=BLUE, markersize=3)
        ax.text(x, .14, label, ha="center", va="top")
    ax.annotate("", xy=(.92, .19), xytext=(.08, .19),
                arrowprops={"arrowstyle": "->", "color": GRAY})
    base.save(fig, "timeline")


def budget_sweep(scores):
    fig, axes = plt.subplots(1, 3, sharey=True, figsize=(7.1, 1.86), layout="constrained")
    for ax, deadline in zip(axes, (4, 8, 12), strict=True):
        totals = [scores[64, deadline, "full"]["safe"], scores[64, deadline, "full"]["true_approve"]]
        ax.axhline(100 * totals[1] / totals[0], color=GRAY, ls=":", lw=1.1, label="Uncompressed")
        for m, color, marker, label in (("bucket", BLUE, "s", "Multiple buckets"),
                                        ("hybrid", ORANGE, "o", "Hybrid")):
            y = [100 * scores[b, deadline, m]["true_approve"] / totals[0] for b in (64, 80, 96)]
            ax.plot((64, 80, 96), y, marker=marker, color=color, label=label, ms=4, lw=1.1,
                    mfc="white" if m == "bucket" else color)
        ax.set(title=f"{deadline}-ms queue deadline", xlabel="Total message (bytes)", xticks=(64, 80, 96),
               ylim=(20, 100), yticks=(20, 40, 60, 80, 100))
        ax.grid(axis="y", color="#d6dbe0", linewidth=.45)
    axes[0].set_ylabel("Compliant approvals (%)")
    axes[-1].legend(loc="lower right", frameon=False, fontsize=7)
    base.save(fig, "budget_sweep")


def slack_plot(positions):
    fig, ax = plt.subplots(figsize=(3.35, 2.05), layout="constrained")
    keys = (("bucket", "Multiple buckets", BLUE, "--"), ("hybrid", "Hybrid", ORANGE, "-"),
            ("full", "Uncompressed", GRAY, ":"))
    for method, label, color, linestyle in keys:
        x = np.sort(positions[method])
        ax.step(x, np.arange(1, len(x) + 1) / len(x), where="post", label=label,
                color=color, linestyle=linestyle, lw=1.2)
    ax.axvline(0, color="#8f9396", lw=.7)
    ax.set(xscale="symlog", xlabel="Certificate excess above threshold (packets)",
           ylabel="Share of compliant episodes", ylim=(0, 1.03))
    ax.legend(loc="lower right", frameon=False, fontsize=7)
    ax.grid(axis="y", color="#d6dbe0", linewidth=.45)
    base.save(fig, "slack")


def example_wire(case, allocation):
    original = engine.raw_arrival_envelope(case["cap"], case["rate"], case["burst"])
    wire = engine.make_wire(case, allocation, original)
    cuts = engine.adaptive_stops(case["floor"], 6 - allocation, case["phase"], False, engine.HORIZON)
    wire["ran"] = (engine.encode_header(case, 0, 1) + b"".join(
        engine.SLOT.pack(*pair) for pair in engine.bin_values(case["floor"], cuts, False)
    )).hex()
    service, envelopes = engine.decode_wire(case, wire)
    assert len(bytes.fromhex(wire["ran"] + wire["edge"]["hybrid"])) == 64
    miss = max(engine.misses_bound(envelopes["hybrid"], engine.shifted(service, j), case["backlog"], 8)[0]
               for j in range(-case["jitter"], case["jitter"] + 1))
    return service, miss


def case_plot(example, services):
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(3.35, 2.57), layout="constrained")
    for ax in axes:
        for t in example["phase"]:
            ax.axvline(t, color="#aeb6bc", linestyle=":", lw=.8)
        ax.grid(axis="y", color="#d6dbe0", linewidth=.45)
    axes[0].stairs(example["cap"], color=GRAY, lw=1.1, label="Planned peak")
    axes[0].stairs(example["arrivals"], color=BLUE, lw=1.0, label="Realized arrivals")
    axes[0].set_ylabel("Arrivals / slot")
    axes[0].legend(frameon=False, fontsize=6.9, loc="upper right")
    axes[1].stairs(example["floor"], color=GRAY, lw=1.1, label="Planned floor")
    for split, style, color, series in zip(("3 / 3", "2 / 4"), ("--", "-"), (BLUE, ORANGE), services, strict=True):
        axes[1].stairs(series, color=color, linestyle=style, lw=1.0, label=split)
    axes[1].set(xlabel="Slot", ylabel="Service / slot", xlim=(0, 60), ylim=(0, 9.7), yticks=(0, 2, 4, 6, 8))
    axes[1].legend(frameon=False, ncol=3, fontsize=6.7, loc="upper right",
                   handlelength=1.2, columnspacing=1)
    base.save(fig, "example")


def pairs(a, b, safe):
    bins = Counter(f"{a[k]}{b[k]}" for k in safe)
    return {tag: bins[tag] for tag in ("11", "10", "01", "00")}


def main():
    data = read_rows(QUEUE, "holdout.jsonl")
    digest = (QUEUE / "holdout.sha256").read_text().split()[0]
    assert SHA[f"{QUEUE.name}/holdout.jsonl"] == digest and len(data) == 648
    selected = read_rows(QUEUE, "holdout_allocation.jsonl")
    summary = {(x["budget"], x["deadline"], x["method"]): x
               for x in read(QUEUE, "holdout_summary.json") if x["group"] == "all"}
    primary = {(r["method"], r["id"]): r for entry in data for r in entry["scores"]
               if (r["budget"], r["deadline"]) == (64, 8)}
    safe = {entry["case"]["id"] for entry in data if primary["full", entry["case"]["id"]]["safe"]}
    chosen = {(r["method"], r["id"]): r for r in selected}
    allocations = read(RADIO, "allocation_ceiling.json")
    split = {(method, edge): {r["id"]: r["decisions"][method][i] for r in allocations["rows"]}
             for method in ("hybrid", "bucket") for i, edge in enumerate((2, 3, 4))}
    comparisons = {
        "hybrid_vs_bucket_2_4": pairs(split["hybrid", 2], split["bucket", 2], safe),
        "hybrid_2_4_vs_3_3": pairs(split["hybrid", 2], split["hybrid", 3], safe),
        "bucket_2_4_vs_3_3": pairs(split["bucket", 2], split["bucket", 3], safe),
    }
    assert comparisons["hybrid_vs_bucket_2_4"] == {"11": 309, "10": 13, "01": 0, "00": 228}
    for method, expected in (("hybrid", 41), ("bucket", 37)):
        p = comparisons[f"{method}_2_4_vs_3_3"]
        assert p["10"] - p["01"] == expected
        assert all(chosen[method, i]["approve"] == split[method, 2][i] and
                   primary[method, i]["approve"] == split[method, 3][i] for i in range(len(data)))
    position = {m: [chosen[m, i]["bound_miss"] - primary["full", i]["floor_volume"] // 20
                    if m != "full" else primary[m, i]["bound_miss"] - primary[m, i]["floor_volume"] // 20
                    for i in sorted(safe)] for m in ("bucket", "hybrid", "full")}
    assert {m: sum(x <= 0 for x in p) for m, p in position.items()} == {"bucket": 309, "hybrid": 322, "full": 488}
    assert all(full <= hib and full <= buck for full, hib, buck in zip(
        position["full"], position["hybrid"], position["bucket"], strict=True))
    common_abstain = [i for i in range(len(safe)) if position["hybrid"][i] > 0 and position["bucket"][i] > 0]
    sharp_abstain = sum(position["full"][i] <= 0 for i in common_abstain)
    assert len(common_abstain) == 228 and sharp_abstain == 166
    families = {}
    for family in sorted({x["case"]["family"] for x in data}):
        ids = [x["case"]["id"] for x in data if x["case"]["family"] == family and x["case"]["id"] in safe]
        families[family] = [len(ids)] + [sum(chosen[m, i]["approve"] for i in ids) for m in ("bucket", "hybrid")]
    assert list(families.values()) == [[140, 98, 100], [159, 77, 80], [138, 76, 83], [113, 58, 59]]
    example_id = min(i for i in safe if split["hybrid", 2][i] and not split["hybrid", 3][i])
    example = next(x["case"] for x in data if x["case"]["id"] == example_id)
    (service_3, bound_3), (service_2, bound_2) = [example_wire(example, k) for k in (3, 2)]
    e = {"id": example_id, "family": example["family"], "count_floor": example["floor_volume"],
         "realized_count": sum(example["arrivals"]), "true_miss": primary["hybrid", example_id]["truth_miss"],
         "bound_3_3": bound_3, "bound_2_4": bound_2, "offset": example["offset"], "marks": example["phase"]}
    assert [e[k] for k in ("id", "count_floor", "realized_count", "true_miss", "bound_3_3", "bound_2_4")] == [
        1, 150, 175, 0, 24, 3]
    epa = read(RADIO, "test_summary.json")
    eva = read(RADIO, "stress_summary.json")
    rank_recount = base.check_decisions(epa, read(RADIO, "calibration.json"))
    assert epa["compliance_counts_by_deadline_ms"] == {"8": 0, "12": 31, "20": 103, "25": 109}
    assert eva["decision"]["shadow_phase4"]["false_approve"] == 7
    assert [(m, epa["decision"][m]["true_approve"], epa["decision"][m]["false_approve"]) for m in (
        "grant", "knn_simple", "knn_telemetry", "shadow_phase12", "shadow_adjusted")] == [
        ("grant", 103, 16), ("knn_simple", 103, 10), ("knn_telemetry", 103, 11),
        ("shadow_phase12", 103, 11), ("shadow_adjusted", 103, 12)]
    tolerance = read(RADIO, "v3_summary.json")
    assert tolerance["rank"] == 226
    print("PASS saved FIFO checksum, paired comparisons, family denominators, certificate excess and decoded example")
    print("PASS 720 recomputed LTE ranks, eight EPA methods and tolerance rank")
    payload = {"sha256": SHA | base.HASHES, "approved_pair_counts": comparisons, "family_safe_bucket_hybrid": families,
               "both_compact_abstain_full_approves": sharp_abstain, "example": e, "epa_decisions": epa["decision"],
               "decision_recount": rank_recount, "tolerance_rank": tolerance["rank"]}
    (ROOT / "extended_numbers.json").write_text(json.dumps(payload, indent=2) + "\n")
    base.architecture()
    base.admission({m: {str(k): sum(split[m, k][i] for i in safe) for k in (2, 3, 4)}
                    for m in ("hybrid", "bucket")}, 488)
    base.service(epa["service"], eva["service"])
    timeline()
    budget_sweep(summary)
    slack_plot(position)
    case_plot(example, (service_3, service_2))


if __name__ == "__main__":
    main()

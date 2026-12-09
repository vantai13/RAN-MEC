"""Regenerate the manuscript figures and check claims against saved evaluations."""

import csv
import hashlib
import json
import re
from bisect import bisect_right
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


ROOT = Path(__file__).resolve().parent
FIG = ROOT / "figures"
REPORTS = ROOT.parent.parent / "brainstorm_idea" / "r2" / "reports"
QUEUE = REPORTS / "2026-12-07_huong3_long_paper"
RADIO = REPORTS / "2026-12-07_huong3_ran_validation"
HASHES = {}
BLUE, ORANGE, GRAY = "#305f8d", "#ad4f25", "#5b6670"
plt.rcParams.update({
    "font.family": "DejaVu Serif", "font.size": 7.6, "axes.linewidth": .65,
    "axes.spines.right": False, "axes.spines.top": False, "pdf.fonttype": 42,
})


def source(folder, name):
    path = folder / name
    raw = path.read_bytes()
    HASHES[str(path.relative_to(REPORTS))] = hashlib.sha256(raw).hexdigest()
    return raw.decode()


def read(folder, name):
    return json.loads(source(folder, name))


def save(fig, name):
    for suffix in ("pdf", "eps"):
        fig.savefig(FIG / f"{name}.{suffix}")
    plt.close(fig)


def architecture():
    fig = plt.figure(figsize=(3.35, 1.70))
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 1), ylim=(0, 1))
    ax.set_axis_off()

    def node(x, y, w, h, label, edge, fill):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.024",
                                    edgecolor=edge, facecolor=fill, linewidth=.8))
        ax.text(x + w * .5, y + h * .5, label, ha="center", va="center")

    def arrow(x1, y1, x2, y2, color):
        ax.annotate("", (x2, y2), (x1, y1), arrowprops={"arrowstyle": "-|>", "color": color, "lw": .85})

    node(.035, .67, .40, .26, "Ready edge replicas\nNew-session dispatch", BLUE, "#edf3f8")
    node(.565, .67, .40, .26, "RAN scheduler\nProtected queue", ORANGE, "#faefe9")
    arrow(.45, .80, .55, .80, GRAY)
    node(.29, .095, .42, .27, "Cutover verifier\nApprove or abstain", GRAY, "#f1f3f4")
    ax.text(.22, .517, "Arrival limits\nand count floor", ha="center", va="center", color=BLUE)
    ax.text(.78, .517, "Service floor,\nbacklog, and offset", ha="center", va="center", color=ORANGE)
    arrow(.23, .66, .23, .61, BLUE)
    arrow(.77, .66, .77, .61, ORANGE)
    arrow(.23, .423, .35, .372, BLUE)
    arrow(.77, .423, .65, .372, ORANGE)
    save(fig, "system")


def admission(splits, full):
    fig, ax = plt.subplots(figsize=(3.35, 2.18), layout="constrained")
    x = (4, 3, 2)
    ax.axhline(full, color=GRAY, linestyle=":", linewidth=1.1, label="Uncompressed")
    for method, label, color, marker, offset in (
            ("hybrid", "Hybrid", ORANGE, "o", 9),
            ("bucket", "Multiple buckets", BLUE, "s", -10)):
        values = [splits[method][str(k)] for k in x]
        ax.plot(x, values, marker=marker, color=color, label=label, lw=1.1, ms=4,
                markerfacecolor="white" if method == "bucket" else color, clip_on=False)
        for n, value in zip(x, values, strict=True):
            ax.annotate(str(value), (n, value), xytext=(0, offset), textcoords="offset points",
                        color=color, ha="center", va="center")
    ax.set(xlim=(4.20, 1.80), ylim=(145, 565), xticks=x, yticks=(150, 250, 350, 450, 550),
           xlabel="Edge / RAN records", ylabel="Certified compliant episodes")
    ax.set_xticklabels(("4 / 2", "3 / 3", "2 / 4"))
    ax.text(2.03, full + 7, str(full), color=GRAY, ha="right", va="bottom")
    ax.legend(loc="upper center", ncol=3, frameon=False, fontsize=6.8,
              columnspacing=.9, handlelength=1.5, handletextpad=.4)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#d6dbe0", linewidth=.45)
    save(fig, "admission")


def service(epa, eva):
    widths = [1, 4, 8, 12]
    fig, axes = plt.subplots(1, 2, figsize=(3.35, 1.94), layout="constrained")
    for ax, metric in zip(axes, ("retained", "violation"), strict=True):
        for data, label, color, marker in ((epa, "EPA", BLUE, "o"), (eva, "EVA", ORANGE, "s")):
            rows = [data[str(w)] for w in widths]
            if metric == "retained":
                values = [100 * row["reserved_share_of_probe"] for row in rows]
            else:
                values = [100 * row["empirical_floor_violations"] / row["episodes"] for row in rows]
            ax.plot(widths, values, marker=marker, color=color, lw=1.05, ms=3, label=label,
                    linestyle="--" if label == "EVA" else "-",
                    markerfacecolor="white" if label == "EVA" else color)
        ax.set(xlabel="Block width (ms)", xticks=widths)
        ax.grid(axis="y", color="#d6dbe0", linewidth=.45)
    axes[0].set(ylabel="Retained payload (%)", ylim=(-3, 87), yticks=(0, 20, 40, 60, 80))
    axes[1].set(ylabel="Probes below reserve (%)", ylim=(-.8, 22), yticks=(0, 5, 10, 15, 20))
    axes[0].legend(loc="upper left", frameon=False, fontsize=7.0, handletextpad=.45)
    save(fig, "service")


def recount_selected(raw):
    counts = Counter()
    seen = set()
    for line in raw.splitlines():
        row = json.loads(line)
        method, edge = row["method"], row["edge_records"]
        key = method, edge, row["id"]
        assert key not in seen
        seen.add(key)
        assert row["bytes"] == 64 and edge + row["ran_records"] == 6
        counts[method, edge, "safe"] += row["safe"]
        counts[method, edge, "unsafe"] += 1 - row["safe"]
        counts[method, edge, "correct"] += row["safe"] * row["approve"]
        counts[method, edge, "false"] += (1 - row["safe"]) * row["approve"]
    return counts


def recount_splits(choices):
    rows = choices["rows"]
    assert len({row["id"] for row in rows}) == len(rows) == 648
    safe = [row for row in rows if row["safe"]]
    assert len(safe) == 550
    splits = {}
    for method, totals in choices["totals"].items():
        assert not any(any(row["decisions"][method]) for row in rows if not row["safe"])
        decisions = [row["decisions"][method] for row in safe]
        splits[method] = {str(edge): sum(x[i] for x in decisions) for i, edge in enumerate((2, 3, 4))}
        assert all(count == totals[f"fixed_edge_{edge}"] for edge, count in splits[method].items())
        assert sum(any(x) for x in decisions) == totals["union"]
    return splits


def check_decisions(summary, calibration):
    raw = source(RADIO, "test_decisions.csv")
    methods = ("goodput", "shadow_flat", "shadow_phase4")
    rows = list(csv.DictReader(raw.splitlines()))
    counts = Counter()
    for row in rows:
        assert int(row["safe"]) == (20 * int(row["late"]) <= int(row["offered"]))
        safe = int(row["safe"])
        for m in methods:
            scores = calibration["unsafe_scores"][m]
            assert len(scores) == 95 and sorted(scores) == scores
            rank = 1 + bisect_right(scores, float(row[f"{m}_score"]))
            approve = 10 * rank <= len(scores) + 1
            assert approve == int(row[f"{m}_approve"])
            counts[m, safe] += approve
    assert len(rows) == 240 and sum(int(row["safe"]) for row in rows) == 103
    values = [(counts[m, 1], counts[m, 0]) for m in methods]
    for m, (good, bad) in zip(methods, values, strict=True):
        assert (good, bad) == (summary["decision"][m]["true_approve"], summary["decision"][m]["false_approve"])
    assert values == [(101, 7), (103, 11), (103, 10)]
    return values


def manuscript_check(draft, sensitivity, decisions, trows):
    abstract = draft.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
    words = len(re.findall(r"\b[A-Za-z0-9]+\b", abstract))
    assert 75 <= words <= 100, words
    assert "adds 41 compliant approvals for the hybrid code" in abstract
    assert "adds 13 at the resulting split" in abstract
    for key in ("322 of 550", "281 and 272", "adds 41 and 37", "adds 13",
                "certifies 488", "281 to 11", "107{,}872 to 68{,}657",
                "4{,}528 frames", r"33.0\%", "11 of 60", "30 probe violations"):
        assert key in draft, key
    for deadline, compliant, pairs in sensitivity:
        cells = " & ".join(f"{bucket} / {hybrid}" for bucket, hybrid in pairs)
        assert f"{deadline} ms & {compliant} & {cells}" in draft
    labels = ("Recent payload goodput", "Flat probe profile", "Four-slot probe profile")
    for label, (compliant, noncompliant) in zip(labels, decisions, strict=True):
        assert f"{label} & $" + f"{compliant}/103$ & $" + f"{noncompliant}/137$" in draft
    for name, mode, percent, violated in trows:
        cells = f"{name} & {mode} & $" + rf"{percent:.1f}\%$ & $" + f"{violated}/240$"
        assert cells in draft
    print(f"PASS manuscript statements and table values, {words}-word abstract")
    return words


def main():
    draft = (ROOT / "main.tex").read_text(encoding="utf-8")
    selection = read(QUEUE, "selection.json")
    allocation = {r["method"]: r for r in read(QUEUE, "holdout_allocation.json")}
    summary = {(r["budget"], r["deadline"], r["method"]): r
               for r in read(QUEUE, "holdout_summary.json") if r["group"] == "all"}
    counts = recount_selected(source(QUEUE, "holdout_allocation.jsonl"))
    choices = read(RADIO, "allocation_ceiling.json")
    splits = recount_splits(choices)
    assert splits == {"hybrid": {"2": 322, "3": 281, "4": 187}, "bucket": {"2": 309, "3": 272, "4": 182}}
    for method, entry in allocation.items():
        chosen = selection[method]
        assert chosen == entry["edge_records"]
        assert (entry["safe"], entry["unsafe"], entry["false_approve"]) == (550, 98, 0)
        assert [counts[method, chosen, k] for k in ("safe", "unsafe", "false")] == [550, 98, 0]
        assert counts[method, chosen, "correct"] == entry["true_approve"]
    assert [allocation[m]["true_approve"] for m in ("slot", "segment", "hybrid_segment")] == [38, 64, 322]
    assert read(QUEUE, "audit.json")["safe_pairs_hybrid_then_bucket"] == {"11": 309, "00": 228, "10": 13}
    full = summary[64, 8, "full"]["true_approve"]
    assert full == 488 and all(r["false_approve"] == 0 for r in summary.values())
    sensitivity = [
        (d, summary[64, d, "bucket"]["safe"],
         [[summary[b, d, m]["true_approve"] for m in ("bucket", "hybrid")] for b in (64, 80, 96)])
        for d in (4, 8, 12)
    ]
    assert sensitivity == [(4, 391, [[117, 118], [152, 146], [164, 163]]),
                           (8, 550, [[272, 281], [352, 358], [372, 377]]),
                           (12, 624, [[436, 443], [485, 497], [507, 512]])]
    ablation = {m: summary[64, 8, m] for m in ("hybrid", "hybrid_no_pack", "hybrid_pointwise")}
    assert [(r["true_approve"], r["miss_gap_total"]) for r in ablation.values()] == [
        (281, 68657), (281, 107872), (11, 263011)]
    ceilings = choices["totals"]
    assert (ceilings["hybrid"]["union"], ceilings["bucket"]["union"]) == (322, 313)
    print("PASS FIFO allocation, paired comparison, sensitivity and ablations")

    tcp = read(QUEUE, "tcp_replay.json")
    events = [event for run in tcp["runs"] for event in run["events"]]
    assert [tcp[k] for k in ("cases", "offered", "frames_received", "misses_on_logical_clock")] == [
        12, 4485, 4528, 421]
    assert len(events) == 4528 and sum(event["id"] < 0 for event in events) == 43
    assert all([event["id"] for event in run["events"]] == sorted(event["id"] for event in run["events"])
               for run in tcp["runs"])
    assert sum(event["id"] >= 0 and event["delivery_slot"] - event["arrival_slot"] >= 8
               for event in events) == 421
    sat = read(RADIO, "saturation.json")
    assert sat["size"] == 12 and all(row["original_30"] == row["double_60"] for row in sat["rows"])
    print("PASS TCP counts and logical late-packet recount, paired overload probe check")

    epa, eva = (read(RADIO, name) for name in ("test_summary.json", "stress_summary.json"))
    epa_service, eva_service = epa["service"], eva["service"]
    assert epa_service["1"]["zero_floor_episodes"] == 96
    assert epa_service["1"]["grant_bytes_exceed_payload_episodes"] == 96
    assert epa_service["8"]["empirical_floor_violations"] == 7
    assert eva_service["8"]["empirical_floor_violations"] == 11 and eva_service["8"]["episodes"] == 60
    assert round(100 * epa_service["8"]["reserved_share_of_probe"], 1) == 33.0
    assert eva["decision"]["shadow_phase4"]["false_approve"] == 7
    assert eva["decision"]["shadow_phase4"]["unsafe"] == 60
    assert all(row["supported_approvals"] == 0 for row in eva["decision"].values())
    assert epa["compliance_counts_by_deadline_ms"] == {"8": 0, "12": 31, "20": 103, "25": 109}
    decisions = check_decisions(epa, read(RADIO, "calibration.json"))

    previous = read(RADIO, "v2_summary.json")["results"]["8"]
    methods = ("add_mean", "scaled_mask2")
    assert [(previous[m]["probe_count"], round(100 * previous[m]["retained_share"], 1),
             previous[m]["episodes_violating_floor"]) for m in methods] == [(180, 65.2, 30), (180, 69.2, 30)]
    latest = read(RADIO, "v3_summary.json")
    tolerance = latest["results"]["8"]
    trows = []
    for method, label in zip(methods, ("Additive mean", "Scaled minimum"), strict=True):
        for mode in ("marginal", "tolerance"):
            row = tolerance[method][mode]
            assert row["probe_count"] == 240
            percent = round(100 * row["retained_packets"] / row["received_packets"], 1)
            trows.append((label, mode.capitalize(), percent, row["episodes_violating_floor"]))
    assert [(row[2], row[3]) for row in trows] == [(43.7, 21), (32.9, 11), (50.0, 19), (32.8, 14)]
    print("PASS radio reserve counts and socket-to-terminal ranks (720 decisions)")
    words = manuscript_check(draft, sensitivity, decisions, trows)
    architecture()
    admission(splits, full)
    service(epa_service, eva_service)
    payload = {
        "source_sha256": HASHES, "abstract_words": words, "equal_byte": allocation,
        "approvals_by_split": splits, "uncompressed_approvals": full, "symmetry_sweep": sensitivity,
        "ablation": ablation, "offline_ceiling": ceilings, "tcp": {k: tcp[k] for k in (
            "cases", "offered", "frames_received", "misses_on_logical_clock")},
        "epa_service": epa_service, "eva_service": eva_service, "epa_decisions": decisions,
        "reserve_calibration_tolerance_and_marginal": trows,
    }
    (ROOT / "numbers.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

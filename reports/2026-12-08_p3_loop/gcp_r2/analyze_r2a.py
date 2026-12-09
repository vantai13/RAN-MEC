"""R2A round-2 analysis of a scored methods folder (frontier.csv).

Claude, 09/12/2026, takeover after Codex ran out of credits. Read-only on the scored files.
Keep rule (R2_COMMON 5, scorer column keep_witness): on >= 1/3 of attainable loss cells (incumbent loss >= 0.5 frame),
the train-selected method variant has G >= 0.5, r >= 0.2, paired CI low > 0, competitor not worse
by > 1 pp, no extra RLF, no extra copy (or a better frontier). Here a stricter second reading also
requires G >= 0.5 with CI low > 0 against B3S (Ngo-style static synchronization, the closest prior).
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

METHODS = ("M1", "M2", "M_SAFE", "M_RATE")
FACTORS = ("env", "size", "bw", "overhead", "speed", "cross", "fps", "load", "accuracy", "lead", "interruption")


def num(x):
    return None if x in ("", "None") else float(x)


def main(folder):
    rows = list(csv.DictReader(open(Path(folder) / "frontier.csv")))
    rows = [r for r in rows if r["scope"] == "attainable"]
    by = defaultdict(dict)
    for r in rows:
        by[r["cell"], int(r["window_ms"])][r["arm"]] = r
    out = []
    for (cell, w), arms in sorted(by.items()):
        sel = [a for a in METHODS if a in arms and arms[a]["tuned_method"] == "1"]
        if not sel:
            continue
        m = arms[sel[0]]
        b3s = arms.get("B3S")
        base_loss = num(m["baseline_loss"])
        g, r_rel, lo = num(m["gain"]), num(m["relative_gain"]), num(m["ci_low"])
        gs, gs_lo = num(m["gain_vs_b3s"]), num(m["sync_ci_low"])
        comp = num(m["competitor_pp"]) or 0.0
        # Primary: the scorer's keep_witness (threshold, CI, no extra RLF, and no trade-off or a better frontier).
        # Cross-check recomputed here from the same columns, competitor and best-effort within 1 pp.
        base_ok = g >= .5 and (r_rel or 0) >= .2 and lo is not None and lo > 0 and num(m["extra_rlf_vs_b0"]) <= 0
        no_trade = comp >= -1 and (num(m["competitor_be_pp"]) or 0) >= -1 and num(m["extra_copy_mb"]) <= 1e-9
        claude_keep = base_ok and (no_trade or m["beats_baseline_frontier"] == "1")
        keep_inc = m["keep_witness"] == "1"
        keep_b3s = gs is not None and gs >= .5 and gs_lo is not None and gs_lo > 0
        # Secondary control (radio schedule of the incumbent, edge always local and ready): the cost of the edge change itself.
        rm_loss, rm_rel = num(m["radio_matched_baseline_loss"]), num(m["radio_matched_relative_gain"])
        rm_keep = (rm_loss is not None and rm_loss >= .5 and g >= .5 and (rm_rel or 0) >= .2 and lo is not None and lo > 0
                   and num(m["extra_rlf_vs_b0"]) <= 0 and (no_trade or m["beats_baseline_frontier"] == "1"))
        best_fixed = max((num(arms[a]["gain"]), a) for a in METHODS if a in arms)
        out.append(dict(cell=cell, window_ms=w, n=int(m["n"]), selected=sel[0], incumbent=m["incumbent"],
                        baseline_loss=base_loss, loss_cell=int(base_loss >= .5), gain=g, relative_gain=r_rel, ci_low=lo,
                        competitor_pp=comp, extra_rlf_vs_b0=num(m["extra_rlf_vs_b0"]), extra_copy_mb=num(m["extra_copy_mb"]),
                        gain_vs_b3s=gs, sync_ci_low=gs_lo, b3s_loss=num(b3s["loss"]) if b3s else None,
                        rm_baseline_loss=rm_loss, rm_loss_cell=int(rm_loss is not None and rm_loss >= .5), rm_relative_gain=rm_rel,
                        rm_keep=int(rm_keep), rm_keep_and_b3s=int(rm_keep and keep_b3s),
                        keep_vs_incumbent=int(keep_inc), keep_vs_incumbent_and_b3s=int(keep_inc and keep_b3s),
                        claude_keep_check=int(claude_keep), best_fixed_arm=best_fixed[1], best_fixed_gain=best_fixed[0],
                        **{f: m[f] for f in FACTORS}))
    dst = Path(folder) / "claude_r2a_cells.csv"
    with dst.open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]))
        wr.writeheader()
        wr.writerows(out)
    lines = [f"# R2A analysis of {folder} (Claude takeover, read-only)", ""]
    for w in (100, 200):
        cw = [r for r in out if r["window_ms"] == w]
        loss = [r for r in cw if r["loss_cell"]]
        k1 = sum(r["keep_vs_incumbent"] for r in loss)
        k2 = sum(r["keep_vs_incumbent_and_b3s"] for r in loss)
        loss5 = [r for r in loss if r["n"] >= 5]
        nd = Counter(min(r["n"], 5) for r in cw)
        lines += [f"## W{w}",
                  f"- test seeds per cell (5 means >= 5): {dict(sorted(nd.items()))}; with n = 1 the bootstrap CI collapses to the value",
                  f"- loss cells with n >= 5: {len(loss5)}, keep vs incumbent {sum(r['keep_vs_incumbent'] for r in loss5)}, "
                  f"keep vs incumbent and B3S {sum(r['keep_vs_incumbent_and_b3s'] for r in loss5)}",
                  f"- attainable cells {len(cw)}, loss cells {len(loss)} ({100*len(loss)/max(1,len(cw)):.1f}%)",
                  f"- keep vs incumbent {k1}/{len(loss)}, keep vs incumbent and B3S {k2}/{len(loss)}, Claude cross-check {sum(r['claude_keep_check'] for r in loss)}",
                  f"- radio-matched control: loss cells {sum(r['rm_loss_cell'] for r in cw)}, keep {sum(r['rm_keep'] for r in cw)}, keep and B3S {sum(r['rm_keep_and_b3s'] for r in cw)}; "
                  f"with n >= 5: loss {sum(r['rm_loss_cell'] for r in cw if r['n'] >= 5)}, keep {sum(r['rm_keep'] for r in cw if r['n'] >= 5)}, keep and B3S {sum(r['rm_keep_and_b3s'] for r in cw if r['n'] >= 5)}",
                  f"- loss cells: mean gain {mean(r['gain'] for r in loss) if loss else float('nan'):.3f}, median {median(r['gain'] for r in loss) if loss else float('nan'):.3f}, "
                  f"mean gain vs B3S {mean(r['gain_vs_b3s'] for r in loss if r['gain_vs_b3s'] is not None) if loss else float('nan'):.3f}",
                  f"- all cells: mean gain {mean(r['gain'] for r in cw):.3f}; CI low > 0 in {sum((r['ci_low'] or 0) > 0 for r in cw)}, "
                  f"CI high < 0 not available here; gain < 0 in {sum(r['gain'] < 0 for r in cw)}",
                  f"- selected variants {dict(Counter(r['selected'] for r in cw))}, incumbents {dict(Counter(r['incumbent'] for r in cw))}",
                  ""]
        for f in FACTORS:
            groups = defaultdict(list)
            for r in loss:
                groups[r[f]].append(r)
            if len(groups) > 1:
                parts = [f"{k}: {len(v)} loss, keep {sum(x['keep_vs_incumbent'] for x in v)}/{sum(x['keep_vs_incumbent_and_b3s'] for x in v)}, "
                         f"G {mean(x['gain'] for x in v):.2f}, G-B3S {mean(x['gain_vs_b3s'] for x in v if x['gain_vs_b3s'] is not None):.2f}"
                         for k, v in sorted(groups.items())]
                lines.append(f"- {f}: " + " | ".join(parts))
        lines.append("")
    (Path(folder) / "claude_r2a_summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1])

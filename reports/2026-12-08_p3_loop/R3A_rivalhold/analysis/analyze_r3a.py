"""R3A and R3A-b readings declared in CARD.md and CARD_B.md (Claude, 09/12/2026). Read-only on scored outputs.

usage: analyze_r3a.py <scored_dir> <raw_dir> [<raw_dir> ...]
Paired per-seed comparisons use the selected test rows (runs.r2a_score.parse); cell-level columns come from the
scorer's frontier.csv (attainable scope, gain vs incumbent, CI, competitor_pp, keep_witness).
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

from runs.r2a_score import ci95, load_checked

LONG = {(50.0, 1.0), (10.0, 1.0)}
ARMS = ("M_RIV", "M_HOLD", "M_SAFE")
REFS = ("INC", "B3S", "M_SAFE", "M_HOLD", "S_WAIT", "B2A", "S_WAIT_P")


def num(x):
    return None if x in ("", "None", None) else float(x)


def main(scored, raws):
    raw = {}
    for folder in raws:
        raw.update(load_checked(Path(folder), False))
    frontier = [r for r in csv.DictReader(open(Path(scored)/"frontier.csv")) if r["scope"] == "attainable"]
    fr = {(r["cell"], int(r["window_ms"]), r["arm"]): r for r in frontier}
    cases = defaultdict(list)
    for (c, w, seed), arms in raw.items():
        if arms["NC"]["attainable"] == "1" and arms["NC"]["zero_solo"] == "0":
            cases[c, w].append(arms)
    out = []
    for (c, w), sample in sorted(cases.items()):
        inc = sample[0]["NC"]["incumbent"]
        base = fr.get((c, w, inc))
        if base is None:
            continue
        row = dict(cell=c, window_ms=w, n=len(sample), env=base["env"], size=float(base["size"]), bw=float(base["bw"]),
                   speed=base["speed"], cross=base["cross"], fps=base["fps"], rivals=base["rivals"], incumbent=inc,
                   baseline_loss=num(base["baseline_loss"]), rm_baseline_loss=num(base["radio_matched_baseline_loss"]),
                   tuned=sample[0]["NC"]["tuned_method"])
        row["long"] = int((row["size"], row["bw"]) in LONG)
        for arm, key in ((a, a) for a in (*ARMS, "TUNED")):
            f = fr.get((c, w, row["tuned"] if arm == "TUNED" else arm))
            if f is None:
                continue
            row[f"{key}_keep"] = int(f["keep_witness"])
            row[f"{key}_G"] = num(f["gain"])
            row[f"{key}_lo"] = num(f["ci_low"])
            row[f"{key}_comp_inc"] = num(f["competitor_pp"])
            row[f"{key}_gain_b3s"] = num(f["gain_vs_b3s"])
            row[f"{key}_b3s_lo"] = num(f["sync_ci_low"])
            row[f"{key}_extra_copy"] = num(f["extra_copy_mb"])
            row[f"{key}_ho_ms"] = num(f["mean_ho_offset_ms"])
        for arm in ARMS:
            if arm not in sample[0]:
                continue
            for ref in REFS:
                r_arm = inc if ref == "INC" else ref
                if ref == arm or r_arm not in sample[0]:
                    continue
                d = [int(a[arm]["met"])-int(a[r_arm]["met"]) for a in sample]
                lo, hi = ci95(d)
                offered = sum(int(a[arm]["rival_offered"]) for a in sample)
                drv = sum(int(a[arm]["rival_met"])-int(a[r_arm]["rival_met"]) for a in sample)
                rlf = sum(int(a[arm]["rlf"])-int(a[r_arm]["rlf"]) for a in sample)
                row[f"{arm}_vs_{ref}_G"] = mean(d)
                row[f"{arm}_vs_{ref}_lo"] = lo
                row[f"{arm}_vs_{ref}_rival_pp"] = 100*drv/offered if offered else 0.
                row[f"{arm}_vs_{ref}_rlf"] = rlf
                row[f"{arm}_vs_{ref}_win"] = int(mean(d) >= .5 and lo is not None and lo > 0 and
                                                   (100*drv/offered if offered else 0.) >= -1 and rlf <= 0)
        out.append(row)
    keys = sorted({k for r in out for k in r}, key=lambda k: (k not in out[0], k))
    dst = Path(scored)/"claude_r3a_cells.csv"
    with dst.open("w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=keys)
        wr.writeheader()
        wr.writerows(out)
    lines = [f"# R3A readings from {scored} (Claude, read-only)", ""]

    def block(title, rows):
        lines.append(f"## {title}: {len(rows)} cells")
        if not rows:
            lines.append("")
            return
        for arm in ARMS:
            if f"{arm}_vs_INC_G" not in rows[0]:
                continue
            g = [r[f"{arm}_vs_INC_G"] for r in rows]
            lines.append(f"- {arm}: mean G vs incumbent {mean(g):.3f}; keep_witness {sum(r.get(f'{arm}_keep', 0) for r in rows)}; "
                         f"rival vs incumbent >= -1 pp in {sum((r.get(f'{arm}_comp_inc') or 0) >= -1 for r in rows)}, "
                         f"mean rival pp {mean((r.get(f'{arm}_comp_inc') or 0) for r in rows):.3f}; "
                         f"mean HO offset {mean((r.get(f'{arm}_ho_ms') or 0) for r in rows):.1f} ms")
            for ref in REFS[1:]:
                if f"{arm}_vs_{ref}_G" in rows[0]:
                    lines.append(f"  - vs {ref}: mean G {mean(r[f'{arm}_vs_{ref}_G'] for r in rows):.3f}, "
                                 f"G>=.5 & CI>0 in {sum(r[f'{arm}_vs_{ref}_G'] >= .5 and (r[f'{arm}_vs_{ref}_lo'] or 0) > 0 for r in rows)}, "
                                 f"reduced-rule win {sum(r[f'{arm}_vs_{ref}_win'] for r in rows)}, "
                                 f"mean rival pp {mean(r[f'{arm}_vs_{ref}_rival_pp'] for r in rows):.3f}, "
                                 f"G<0 in {sum(r[f'{arm}_vs_{ref}_G'] < 0 for r in rows)}")
        lines.append(f"- round-2 tuned method: mean G vs incumbent {mean((r.get('TUNED_G') or 0) for r in rows):.3f}, "
                     f"keep_witness {sum(r.get('TUNED_keep', 0) for r in rows)}, gain vs B3S > 0 in {sum((r.get('TUNED_gain_b3s') or 0) > 0 for r in rows)}, "
                     f"G>=.5 & CI>0 vs incumbent in {sum((r.get('TUNED_G') or 0) >= .5 and (r.get('TUNED_lo') or 0) > 0 for r in rows)}")
        lines.append("")

    for w in (200, 100):
        cw = [r for r in out if r["window_ms"] == w]
        n5 = [r for r in cw if r["n"] >= 5]
        loss_long = [r for r in n5 if r["long"] and (r["baseline_loss"] or 0) >= .5]
        rm_long = [r for r in n5 if r["long"] and (r["rm_baseline_loss"] or 0) >= .5]
        block(f"W{w}, long copy, main-control loss cells, n>=5", loss_long)
        block(f"W{w}, long copy, radio-matched loss cells, n>=5", rm_long)
        block(f"W{w}, all cells n>=5", n5)
        block(f"W{w}, all cells n<5 (mostly UMi, CI weak)", [r for r in cw if r["n"] < 5])
        for name, rows in (("50 MB/1 Gb/s n>=5", [r for r in n5 if (r["size"], r["bw"]) == (50., 1.)]),
                           ("10 MB/1 Gb/s n>=5", [r for r in n5 if (r["size"], r["bw"]) == (10., 1.)])):
            if rows and "M_RIV_vs_INC_G" in rows[0]:
                lines.append(f"- P5 size: {name}: M_RIV mean G vs incumbent {mean(r['M_RIV_vs_INC_G'] for r in rows):.3f} ({len(rows)} cells)")
        for x in ("2", "5", "10", "20"):
            rows = [r for r in n5 if r["long"] and r["cross"] == x]
            if rows and "M_RIV_vs_INC_G" in rows[0]:
                lines.append(f"- P5 cross {x} ms (long copy n>=5): M_RIV mean G vs incumbent {mean(r['M_RIV_vs_INC_G'] for r in rows):.3f} ({len(rows)} cells)")
        for v in ("3", "30", "60"):
            rows = [r for r in loss_long if r["speed"] == v]
            if rows and "M_HOLD_vs_S_WAIT_G" in rows[0]:
                lines.append(f"- PB3 speed {v} (long-copy loss n>=5): M_HOLD minus S_WAIT {mean(r['M_HOLD_vs_S_WAIT_G'] for r in rows):.3f} ({len(rows)} cells)")
        lines.append("")
    (Path(scored)/"claude_r3a_summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])

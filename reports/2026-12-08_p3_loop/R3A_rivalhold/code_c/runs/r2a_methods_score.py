"""Score the selected readiness variant and report protected/rival/copy frontiers."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

from p3m.readiness import MATCHED_PREP, METHODS
from runs.r2a import cell_id, load_cells, write_rows
from runs.r2a_score import BASE, ci95, load_checked, summary


def points(comp, raw):
    groups = defaultdict(list)
    for r in comp:
        if r["scope"] == "attainable" and r["arm"] in (*BASE, *MATCHED_PREP, *METHODS):
            groups[r["cell"], r["window_ms"]].append(dict(r))
    by_cell = defaultdict(list)
    for (cell, w, seed), arms in raw.items():
        if arms["NC"]["attainable"] == "1":
            by_cell[cell, w].append(arms)

    def axes(r):
        return (r["loss"], -r["rival_met"], -r["be_bytes"], r["rlf_total"], r["copied_mb"])

    def is_dominated(a, refs):
        x = axes(a)
        return any(all(b <= p for p, b in zip(x, axes(r), strict=True)) and
                   any(b < p for p, b in zip(x, axes(r), strict=True)) for r in refs)

    output = []
    for key, rows in groups.items():
        cases = by_cell[key]
        baseline = next(r for r in rows if r["arm"] == r["incumbent"])
        selected = cases[0]["NC"].get("tuned_method", "")
        assert all(q["NC"].get("tuned_method", "") == selected for q in cases)
        b0 = next(r for r in rows if r["arm"] == "B0")
        b1 = next(r for r in rows if r["arm"] == "B1")
        b3a = next(r for r in rows if r["arm"] == "B3A")
        b3s = next((r for r in rows if r["arm"] == "B3S"), None)
        baseline_only = [r for r in rows if r["arm"] in BASE]
        baseline_boundary = [r for r in baseline_only if not is_dominated(r, baseline_only)]
        for r in rows:
            relative_be = 100*(r["be_bytes"]-baseline["be_bytes"])/r["be_offered"] if r["be_offered"] else 0
            copy_extra = r["copied_mb"]-baseline["copied_mb"]
            keeps_rival = (r["competitor_pp"] or 0) >= -1 and relative_be >= -1
            no_extra_rlf = r["rlf_total"] <= min(b0["rlf_total"], baseline["rlf_total"])
            frontier_gain = (r["arm"] in METHODS and not is_dominated(r, rows) and
                             any(is_dominated(b, (r,)) for b in baseline_boundary))
            meets_threshold = r["gain"] >= .5 and (r["relative_gain"] or 0) >= .2
            positive = r["ci_low"] is not None and r["ci_low"] > 0
            matched_base = r["radio_matched_baseline_loss"]
            matched_relative = r["gain"]/matched_base if matched_base is not None and matched_base > 0 else None
            sync_gains = [int(q[r["arm"]]["met"])-int(q["B3S"]["met"]) for q in cases] if b3s else []
            sync_low, sync_high = ci95(sync_gains)
            output.append(dict(**r, tuned_method=int(r["arm"] == selected),
                               on_frontier=int(not is_dominated(r, rows)),
                               beats_baseline_frontier=int(frontier_gain), gain_vs_b1=r["met"]-b1["met"],
                               gain_vs_b3a=r["met"]-b3a["met"],
                               gain_vs_b3s=mean(sync_gains) if sync_gains else None, sync_ci_low=sync_low, sync_ci_high=sync_high,
                               competitor_be_pp=relative_be,
                               extra_copy_mb=copy_extra, extra_rlf_vs_b0=r["rlf_total"]-b0["rlf_total"],
                               beats_threshold=int(meets_threshold), positive_ci=int(positive),
                               no_tradeoff=int(keeps_rival and no_extra_rlf and copy_extra <= 1e-9),
                               radio_matched_relative_gain=matched_relative,
                               keep_witness=int(r["engine"] == "slot" and meets_threshold and positive and (r["rlf_total"]-b0["rlf_total"]) <= 0 and
                                                ((keeps_rival and no_extra_rlf and copy_extra <= 1e-9) or frontier_gain))))
    return output


def mechanisms(raw):
    records = defaultdict(list)
    status = defaultdict(int)
    for (c, w, seed), arms in raw.items():
        if arms["NC"]["attainable"] != "1":
            continue
        for arm in METHODS:
            m, b1, b0, b3a = (arms[k] for k in (arm, "B1", "B0", "B3A"))
            if m["hint_correct"] == "0":
                group = "wrong_hint"
            elif (float(b1["size"])/float(b1["bw"])*8 <= (int(b1["ho"])-int(b1["copy_start"]))*0.5
                  and int(b1["copy_start"]) < int(b1["ho"])):
                group = "first_copy_before_B1_HO"
            else:
                group = "first_copy_still_pending_at_B1_HO"
            gain = int(m["met"])-int(b1["met"])
            prep = int(m["met"])-int(b3a["met"])
            rlf = int(m["rlf"])-int(b0["rlf"])
            wait = (int(m["ho"])-int(b1["ho"]))*0.5
            usable = float(m["usable_ms"])
            joint = m["ho"] == m["commit"]
            hidden = joint and int(m["break_end"]) <= int(m["resume"])
            for factor, level in (("hint_and_copy", group), ("speed", m["speed"]),
                                  ("radio_interruption_ms", m["interruption"]), ("all", "all")):
                row_key = w, arm, factor, level
                records[row_key].append((gain, prep, rlf, wait, usable, c, seed, joint, hidden))
            status[w, arm, m["reason"]] += 1
    summary_rows = []
    for (w, arm, factor, level), rows in sorted(records.items()):
        summary_rows.append(dict(window_ms=w, arm=arm, factor=factor, level=level,
                                 pairs=len(rows), cells=len({r[5] for r in rows}), unique_seeds=len({r[6] for r in rows}),
                                 mean_gain_vs_b1=mean(r[0] for r in rows), mean_gain_vs_b3a=mean(r[1] for r in rows),
                                 positive_vs_b1=sum(r[0] > 0 for r in rows), negative_vs_b1=sum(r[0] < 0 for r in rows),
                                 extra_rlf_vs_b0=sum(r[2] for r in rows), rlf_increases=sum(r[2] > 0 for r in rows),
                                 coexecuted=sum(r[7] for r in rows), hidden_break=sum(r[8] for r in rows),
                                 mean_ho_shift_vs_b1_ms=mean(r[3] for r in rows), mean_usable_or_cap_ms=mean(r[4] for r in rows)))
    reasons = [dict(window_ms=w, arm=arm, reason=reason, pairs=count) for (w, arm, reason), count in sorted(status.items())]
    return summary_rows, reasons


def matched_speed(raw):
    groups = defaultdict(dict)
    for (cell, w, seed), arms in raw.items():
        if arms["NC"]["attainable"] != "1":
            continue
        fields = cell.split("_")
        speed = int(fields.pop(5))
        key = (tuple(fields), w, seed)
        groups[key][speed] = arms
    result = defaultdict(list)
    for (_, w, seed), speeds in groups.items():
        if not {3, 30, 60} <= speeds.keys():
            continue
        for v in (3, 30, 60):
            arms = speeds[v]
            for arm in METHODS:
                p, ref = arms[arm], arms["B1"]
                result[w, arm, v].append((int(p["met"])-int(ref["met"]),
                                          float(p["usable_ms"]), seed))
    return [dict(window_ms=w, arm=arm, speed_kmh=v, matched_pairs=len(rows),
                 unique_seeds=len({seed for _, _, seed in rows}), mean_gain_vs_b1=mean(g for g, _, _ in rows),
                 mean_usable_or_cap_ms=mean(t for _, t, _ in rows))
            for (w, arm, v), rows in sorted(result.items())]


def operating_frontier(path, raw):
    groups = defaultdict(list)
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            if row["split"] != "test" or not row.get("frontier_tag") or row["attainable"] != "1":
                continue
            key = row["cell"], int(row["window_ms"]), int(row["seed"])
            reference = raw[key][row["incumbent"]]
            groups[row["cell"], int(row["window_ms"]), row["arm"], row["knobs"], row["frontier_tag"]].append((row, reference))
    points = defaultdict(list)
    for (c, w, arm, knobs, tag), rows in groups.items():
        n = len(rows)
        avg = lambda k: mean(float(row[k]) for row, _ in rows)
        refs = lambda k: mean(float(ref[k]) for _, ref in rows)
        offered = avg("rival_offered")
        competitor_pp = 100*(avg("rival_met")-refs("rival_met"))/offered if offered else 0
        points[c, w].append(dict(cell=c, window_ms=w, arm=arm, knobs=knobs, training_objectives=tag,
                                n=n, protected_loss=avg("loss"), protected_gain=avg("met")-refs("met"),
                                competitor_pp=competitor_pp, rival_met=avg("rival_met"), rival_offered=offered,
                                be_bytes=avg("be_bytes"), be_offered=avg("be_offered"),
                                rlf=round(n*avg("rlf")), copied_mb=avg("copied_mb")))

    def vector(r):
        return (r["protected_loss"], -r["rival_met"], -r["be_bytes"], r["rlf"], r["copied_mb"])

    def strictly_better(a, b):
        return (all(u <= v for u, v in zip(vector(a), vector(b), strict=True)) and
                any(u < v for u, v in zip(vector(a), vector(b), strict=True)))

    output = []
    for rows in points.values():
        references = [b for b in rows if b["arm"] in BASE]
        baseline_front = [b for b in references if not any(strictly_better(r, b) for r in references)]
        for r in rows:
            output.append(dict(**r, on_frontier=int(not any(strictly_better(b, r) for b in rows)),
                               strictly_dominates_baseline_front=int(any(strictly_better(r, b) for b in baseline_front))))
    return output


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("out", type=Path)
    cli.add_argument("--mechanism-panel", type=Path)
    cli.add_argument("--combine", nargs="+", type=Path)
    args = cli.parse_args()
    raw = {}
    inputs = args.combine or (args.out,)
    for folder in inputs:
        incoming = load_checked(folder, False)
        if raw.keys() & incoming.keys():
            raise ValueError(f"Repeated cell/window/seed while merging {folder}")
        raw.update(incoming)
    if args.combine:
        args.out.mkdir(parents=True, exist_ok=False)
        (args.out/"inputs.json").write_text(json.dumps([str(p) for p in inputs], indent=2)+"\n")
    cells, comp = summary(raw)
    frontier = points(comp, raw)
    secondary, reasons = mechanisms(raw)
    operating = [p for folder in inputs if json.loads((folder/"config.json").read_text()).get("frontier")
                 for p in operating_frontier(folder/"raw.csv", raw)]
    if operating:
        by_arm = {(r["cell"], r["window_ms"], r["arm"]): r for r in operating
                  if "protected" in r["training_objectives"]}
        for r in frontier:
            point = by_arm.get((r["cell"], r["window_ms"], r["arm"]))
            if point:
                wins = r["arm"] in METHODS and point["on_frontier"] and point["strictly_dominates_baseline_front"]
                r["beats_baseline_frontier"] = int(bool(wins))
                r["on_frontier"] = point["on_frontier"]
                r["keep_witness"] = int(bool(r["engine"] == "slot" and r["beats_threshold"] and r["positive_ci"] and
                                             r["extra_rlf_vs_b0"] <= 0 and (r["no_tradeoff"] or wins)))
        write_rows(args.out/"operating_frontier.csv", operating)
    write_rows(args.out/"frontier.csv", frontier)
    write_rows(args.out/"mechanisms.csv", secondary)
    write_rows(args.out/"reasons.csv", reasons)
    if args.mechanism_panel:
        ids = {cell_id(c) for c in load_cells(args.mechanism_panel)}
        controlled = {k:v for k,v in raw.items() if k[0] in ids}
        checks, _ = mechanisms(controlled)
        write_rows(args.out/"mechanisms_controlled.csv", checks)
        write_rows(args.out/"speed_matched.csv", matched_speed(controlled))
    for w in (100, 200):
        eligible = [r for r in frontier if r["window_ms"] == w and r["tuned_method"]]
        loss = [r for r in eligible if r["baseline_loss"] >= .5]
        loss_radio = [r for r in eligible if r["radio_matched_baseline_loss"] is not None and r["radio_matched_baseline_loss"] >= .5]
        print(dict(window_ms=w, eligible=len(eligible), loss=len(loss), radio_loss=len(loss_radio),
                   candidate_pairs=sum(r["n"] for r in eligible), positive=sum(r["positive_ci"] for r in eligible),
                   negative=sum(r["ci_high"] is not None and r["ci_high"] < 0 for r in eligible),
                   witnesses=sum(r["keep_witness"] for r in loss),
                   threshold=sum(r["beats_threshold"] for r in loss),
                   mean_gain=mean(r["gain"] for r in eligible) if eligible else None))
    assert not any(row["or_n"] < row["attainable_n"] and row["missing_or_n"] == 0 and row["incumbent_rlf_n"] == 0 for row in cells)


if __name__ == "__main__":
    main()

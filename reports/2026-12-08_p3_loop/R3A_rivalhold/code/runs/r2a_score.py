"""Reconstruct paired train selections, held-out comparisons and premise gates."""

import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path

import numpy as np

from runs.r2a import write_rows


BASE = ("B0", "B1", "B2", "B3")
FACTORS = ("region", "size", "dynamic", "bw", "overhead", "speed", "cross", "lead", "accuracy",
           "env", "fps", "budget", "interruption", "load", "rivals")


def ci95(values):
    if len(values) < 2:
        return None, None
    rng = np.random.default_rng(27183)
    x = np.asarray(values, dtype=float)
    means = x[rng.integers(len(x), size=(2000, len(x)))].mean(axis=1)
    low, high = np.quantile(means, (.025, .975))
    return float(low), float(high)


def parse(path):
    selected = defaultdict(dict)
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            if row["split"] != "test" or row["selected"] != "1":
                continue
            group = selected[row["cell"], int(row["window_ms"]), int(row["seed"])]
            if row["arm"] in group:
                raise ValueError(f"Duplicate selection for {row['cell']}, {row['seed']}, {row['arm']}")
            group[row["arm"]] = row
    return selected


def summary(selected):
    buckets = defaultdict(list)
    for (c, w, seed), arms in selected.items():
        nc = arms["NC"]
        for arm, row in arms.items():
            assert row["loss"] == str(int(nc["met"]) - int(row["met"]))
            for k in ("offered", "rival_offered", "be_offered", "cohort_first", "cohort_stop_exclusive"):
                assert row[k] == nc[k], (c, w, seed, arm, k)
            assert row["attainable"] == nc["attainable"]
            if arm == "OR":
                assert int(row["rlf"]) == 0
        oracle = arms.get("OR")
        if oracle is not None:
            for arm, row in arms.items():
                if arm not in ("NC", "NC_RADIO") and row["rlf"] == "0":
                    assert int(oracle["met"]) >= int(row["met"]), (c, w, seed, arm)
        buckets[c, w].append(arms)
    rows = []
    comparisons = []
    for (c, w), cases in buckets.items():
        nc = cases[0]["NC"]
        incumbent = nc["incumbent"]
        eligible = [arms for arms in cases if arms["NC"]["attainable"] == "1" and arms["NC"]["zero_solo"] == "0"]
        matched = [arms for arms in eligible if "OR" in arms and arms[incumbent]["rlf"] == "0"]
        impossible = len(cases)-len(eligible)
        for scope, sample in (("attainable", eligible), ("unattainable", [a for a in cases if a not in eligible])):
            if not sample:
                continue
            for arm in sorted(set.intersection(*(set(a) for a in sample))):
                observed = [a[arm] for a in sample]
                reference = [a[incumbent] for a in sample]
                avg = lambda k: sum(float(o[k]) for o in observed)/len(observed)
                gain = np.asarray([int(o["met"])-int(b["met"]) for o, b in zip(observed, reference, strict=True)])
                ci = ci95(gain)
                base_loss = np.mean([float(b["loss"]) for b in reference])
                r = float(np.mean(gain)/base_loss) if base_loss > 0 else None
                mobile_ctrl = [int(a["NC_RADIO"]["met"]) for a in sample if "NC_RADIO" in a]
                radio_loss = np.mean([v-int(o["met"]) for v, o in zip(mobile_ctrl, observed, strict=True)]) if len(mobile_ctrl) == len(sample) else None
                radio_base = np.mean([v-int(o["met"]) for v, o in zip(mobile_ctrl, reference, strict=True)]) if len(mobile_ctrl) == len(sample) else None
                rivals = sum(int(o["rival_offered"]) for o in observed)
                d_rivals = sum(int(o["rival_met"])-int(b["rival_met"]) for o, b in zip(observed, reference, strict=True))
                comparisons.append(dict(cell=c, window_ms=w, engine=nc["engine"], scope=scope, **{k:nc[k] for k in FACTORS},
                                        arm=arm, incumbent=incumbent, n=len(sample), met=avg("met"),
                                        offered=avg("offered"), loss=avg("loss"), baseline_loss=base_loss,
                                        gain=float(np.mean(gain)), gain_median=float(np.median(gain)),
                                        radio_matched_loss=radio_loss, radio_matched_baseline_loss=radio_base,
                                        ci_low=ci[0], ci_high=ci[1], relative_gain=r,
                                        competitor_pp=100*d_rivals/rivals if rivals else None,
                                        rival_met=avg("rival_met"), rival_offered=avg("rival_offered"),
                                        be_bytes=avg("be_bytes"), be_offered=avg("be_offered"),
                                        rlf_total=sum(int(o["rlf"]) for o in observed),
                                        baseline_rlf_total=sum(int(b["rlf"]) for b in reference),
                                        cap_fallback=sum(o["reason"] == "cap_fallback" for o in observed),
                                        copied_mb=avg("copied_mb"), wrong_mb=avg("wrong_mb"),
                                        mean_ho_offset_ms=np.mean([.5*(int(o["ho"])-int(o["anchor"])) for o in observed]),
                                        mean_break_ms=np.mean([.5*(int(o["break_end"])-int(o["commit"])) for o in observed])))
        row = dict(cell=c, window_ms=w, **{k:nc[k] for k in FACTORS}, incumbent=incumbent,
                   planned_n=len(cases), attainable_n=len(eligible), unattainable_n=impossible,
                   zero_solo_n=sum(a["NC"]["zero_solo"] == "1" for a in cases), or_n=len(matched),
                   missing_or_n=sum("OR" not in a for a in eligible),
                   incumbent_rlf_n=sum(a[incumbent]["rlf"] != "0" for a in eligible),
                   incumbent_cap_n=sum(a[incumbent]["reason"] == "cap_fallback" for a in eligible),
                   b2_cap_n=sum(a["B2"]["reason"] == "cap_fallback" for a in eligible), oracle_comparable=int(bool(eligible) and len(eligible) == len(matched)),
                   baseline_loss=np.mean([float(a[incumbent]["loss"]) for a in eligible]) if eligible else None,
                   loss_cell=None, radio_baseline_loss=None, radio_loss_cell=None,
                   oracle_loss=None, H_joint=None, H_median=None, H_ci_low=None, H_ci_high=None,
                   H_upper=None, oracle_exact_n=None, H_below_05=None, b2_loss=None, b2_gap=None,
                   b2_rlf=None, b2_close=None, b2_close_with_cap=None)
        if eligible:
            row["loss_cell"] = int(row["baseline_loss"] >= .5)
        if eligible and all("NC_RADIO" in a for a in eligible):
            row["radio_baseline_loss"] = np.mean([int(a["NC_RADIO"]["met"])-int(a[incumbent]["met"])
                                                  for a in eligible])
            row["radio_loss_cell"] = int(row["radio_baseline_loss"] >= .5)
        if row["oracle_comparable"]:
            n = len(matched)
            or_loss = sum(int(a["OR"]["loss"]) for a in matched)/n
            b2 = sum(int(a["B2"]["loss"]) for a in matched)/n
            b2_rlf = sum(int(a["B2"]["rlf"]) for a in matched)
            h = [int(a["OR"]["met"])-int(a[incumbent]["met"]) for a in matched]
            upper = sum(int(a["OR"].get("or_upper") or a["OR"]["met"])-int(a[incumbent]["met"])
                        for a in matched)/n
            n_exact = sum(a["OR"].get("or_exact", "1") == "1" for a in matched)
            or_loss_lower = row["baseline_loss"] - upper
            lo, hi = ci95(h)
            close = b2_rlf == 0 and (b2-or_loss_lower <= .5 or (or_loss_lower > 0 and b2-or_loss_lower <= .2*or_loss_lower))
            row.update(oracle_loss=or_loss, H_joint=sum(h)/n, H_median=float(np.median(h)), H_ci_low=lo,
                       H_ci_high=hi, H_upper=upper, oracle_exact_n=n_exact,
                       H_below_05=int(upper < .5 and row["incumbent_cap_n"] == 0), b2_loss=b2, b2_gap=b2-or_loss,
                       b2_rlf=b2_rlf, b2_close=int(close and row["b2_cap_n"] == 0), b2_close_with_cap=int(close))
        rows.append(row)
    return rows, comparisons


def metrics(rows):
    output = []
    contrasts = (("all", "all"), *((k, v) for k in FACTORS for v in sorted({r[k] for r in rows})))
    for w in sorted({r["window_ms"] for r in rows}):
        for key, value in contrasts:
            for region in ("all", "source_anchored", "extended_sensitivity"):
                group = [r for r in rows if r["window_ms"] == w and
                         (key == "all" or r[key] == value) and (region == "all" or r["region"] == region)]
                if not group:
                    continue
                ok = [r for r in group if r["attainable_n"]]
                joint = [r for r in ok if r["oracle_comparable"]]
                losses = [r for r in ok if r["loss_cell"]]
                joint_loss = [r for r in joint if r["loss_cell"]]
                n_low = sum(r["H_below_05"] for r in joint)
                n_close = sum(r["b2_close"] for r in joint_loss)
                output.append(dict(window_ms=w, region=region, factor=key, level=value, planned=len(group),
                                   attainable=len(ok), loss_cells=len(losses),
                                   radio_loss_cells=sum(r["radio_loss_cell"] or 0 for r in ok),
                                   radio_ref_cells=sum(r["radio_loss_cell"] is not None for r in ok), available_pairs=sum(r["attainable_n"] for r in group),
                                   excluded_pairs=sum(r["unattainable_n"] for r in group),
                                   zero_solo_pairs=sum(r["zero_solo_n"] for r in group),
                                   oracle_cells=len(joint), oracle_loss_cells=len(joint_loss), low_headroom=n_low,
                                   oracle_exact_pairs=sum(r["oracle_exact_n"] for r in joint),
                                   incumbent_cap_pairs=sum(r["incumbent_cap_n"] for r in ok),
                                   b2_cap_pairs=sum(r["b2_cap_n"] for r in ok),
                                   b2_close=n_close, b2_close_with_cap=sum(r["b2_close_with_cap"] for r in joint_loss),
                                   kill_h=bool(ok) and n_low*3 > len(ok)*2,
                                   kill_b2=bool(losses) and n_close*3 > len(losses)*2,
                                   mean_headroom=np.mean([r["H_joint"] for r in joint]) if joint else None))
    return output


def load_checked(folder, allow_partial):
    raw = parse(folder/"raw.csv")
    cfg = json.loads((folder/"config.json").read_text())
    inventory = defaultdict(set)
    for c, w, seed in raw:
        inventory[c, w].add(seed)
    full = len(inventory) == cfg["cells"]*2 and all(s == set(cfg["test"]) for s in inventory.values())
    if not full and not allow_partial:
        raise ValueError(f"Incomplete cell/seed inventory for {folder}")
    return raw


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("out", type=Path)
    cli.add_argument("--allow-partial", action="store_true")
    cli.add_argument("--combine", nargs="+", type=Path)
    args = cli.parse_args()
    raw = {}
    for folder in args.combine or (args.out,):
        incoming = load_checked(folder, args.allow_partial)
        if raw.keys() & incoming.keys():
            raise ValueError(f"Repeated cell/window/seed while merging {folder}")
        raw.update(incoming)
    if args.combine:
        args.out.mkdir(parents=True, exist_ok=False)
        (args.out/"inputs.json").write_text(json.dumps([str(p) for p in args.combine], indent=2)+"\n")
    cells, comparisons = summary(raw)
    region = metrics(cells)
    write_rows(args.out/"cells.csv", cells)
    write_rows(args.out/"comparisons.csv", comparisons)
    write_rows(args.out/"regions.csv", region)
    print(json.dumps([r for r in region if r["factor"] == "all"], indent=2))


if __name__ == "__main__":
    main()

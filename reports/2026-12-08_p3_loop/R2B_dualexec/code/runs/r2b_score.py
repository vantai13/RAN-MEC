"""Independent aggregation of the immutable, paired R2B CSV records."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

import numpy as np

from p3m.config import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED
from runs.r2b import (BASE, FIXED, METHODS, RESOURCE_FIELDS, SCORE_FIELDS, avg, matched_baseline, mixed_row,
                      pair_row, rank, write_csv)
from runs.r2b_config import BUDGETS


def read_csv(path):
    with path.open(newline="") as stream:
        return tuple(csv.DictReader(stream))


def confidence(rows):
    gain = np.array([float(row["gain"]) for row in rows])
    loss = np.array([float(row["baseline_loss"]) for row in rows])
    indices = np.random.default_rng(BOOTSTRAP_SEED).integers(
        len(rows), size=(BOOTSTRAP_DRAWS, len(rows)))
    draws = gain[indices].mean(axis=1)
    low, high = np.quantile(draws, (.025, .975))
    boot_loss = loss[indices].mean(axis=1)
    valid = boot_loss > 0
    relevant = loss > 0
    r_low, r_high = (np.quantile(draws[valid] / boot_loss[valid], (.025, .975))
                     if any(valid) else (None, None))
    return dict(gain_mean=float(gain.mean()), gain_median=float(np.median(gain)),
                ci_lo=float(low), ci_hi=float(high),
                relative_gain=float(gain.mean() / loss.mean()) if loss.mean() > 0 else None,
                relative_median=float(np.median(gain[relevant] / loss[relevant])) if any(relevant) else None,
                relative_seed_n=int(sum(relevant)), relative_ci_lo=r_low, relative_ci_hi=r_high,
                relative_bootstrap_n=int(sum(valid)))


def totals(rows, name):
    return sum(float(x[name]) for x in rows)


def summary_group(rows, meta, all_count, population):
    exemplar = rows[0]
    n = len(rows)
    first = dict(cell=meta["cell"], panel=meta["panel"], population=population, region=meta["region"],
                 reviewer=meta["reviewer"], w=int(exemplar["w"]), budget=int(exemplar["budget"]),
                 contrast=exemplar["contrast"], n=n, n_total=all_count,
                 baseline=exemplar["baseline_family"], baseline_knobs=exemplar["baseline_knobs"],
                 method=exemplar["method_family"], method_knobs=exemplar["method_knobs"],
                 strongest=exemplar["strongest_unmatched"],
                 strongest_loss=totals(rows, "strongest_unmatched_loss") / n,
                 baseline_loss=totals(rows, "baseline_loss") / n,
                 method_loss=totals(rows, "method_loss") / n)
    for side in ("baseline", "method"):
        fields = ("met", "offered", "rival_met", "rival_offered", "be_bytes", "be_offered_bytes",
                  "dup_air_bytes", "dup_gnb_bytes", "overlap", "output_overlap")
        for key in fields:
            amount = totals(rows, f"{side}_{key}")
            first[f"{side}_{key}"] = amount / n if key.endswith("overlap") else amount
    first["rival_pp_delta"] = 100 * (first["method_rival_met"] - first["baseline_rival_met"]) / first[
        "baseline_rival_offered"]
    first["overlap_delta"] = first["method_overlap"] - first["baseline_overlap"]
    first["output_overlap_delta"] = first["method_output_overlap"] - first["baseline_output_overlap"]
    first["be_bytes_delta"] = first["method_be_bytes"] - first["baseline_be_bytes"]
    be_offered = first["baseline_be_offered_bytes"]
    first["be_pp_delta"] = 100 * first["be_bytes_delta"] / be_offered if be_offered else 0
    first["dup_air_bytes_delta"] = first["method_dup_air_bytes"] - first["baseline_dup_air_bytes"]
    first["dup_gnb_bytes_delta"] = first["method_dup_gnb_bytes"] - first["baseline_dup_gnb_bytes"]
    first.update(confidence(rows))
    first["pass_magnitude"] = int(first["baseline_loss"] >= .5 and first["gain_mean"] >= .5
                                  and first["relative_gain"] >= .20 and first["ci_lo"] > 0)
    first["pass_direct"] = int(first["pass_magnitude"] and first["rival_pp_delta"] >= -1 - 1e-10
                               and first["be_pp_delta"] >= -1 - 1e-10
                               and first["overlap_delta"] <= 1e-10
                               and first["output_overlap_delta"] <= 1e-10
                               and first["dup_air_bytes_delta"] <= 1e-10
                               and first["dup_gnb_bytes_delta"] <= 1e-10)
    for k in ("mb", "dynamic", "bw", "overhead", "cv", "fps", "app", "load", "rivals", "trigger",
              "x", "limit", "hold", "profile", "warm"):
        first[k] = meta[k]
    return first


def frontier_rows(records, meta):
    grouped = defaultdict(list)
    for row in records:
        if row["split"] != "explore" or not int(row["attainable"]):
            continue
        if row["family"] == "CONTROL":
            continue
        for budget in row["budget_membership"].split("|"):
            grouped[(int(row["w"]), int(budget), row["family"], row["knobs"])].append(row)
    values = defaultdict(list)
    for (w, b, family, knobs), rows in grouped.items():
        n = len(rows)
        values[w, b].append(dict(
            cell=meta["cell"], region=meta["region"], w=w, budget=b, family=family,
            knobs=knobs, n=n, loss=totals(rows, "loss") / n,
            rival_loss=(totals(rows, "control_rival_met") - totals(rows, "rival_met")) / n,
            be_loss_B=(totals(rows, "control_be_bytes") - totals(rows, "be_bytes")) / n,
            overlap=totals(rows, "overlap") / n, output_overlap=totals(rows, "output_overlap") / n,
            dup_air_B=totals(rows, "dup_air_bytes") / n, dup_gnb_B=totals(rows, "dup_gnb_bytes") / n))
    axes = ("loss", "rival_loss", "overlap")
    costs = (*axes, "output_overlap", "dup_air_B", "dup_gnb_B", "be_loss_B")

    def dominates(left, right, fields):
        differences = tuple(left[key] - right[key] for key in fields)
        return all(d <= 1e-10 for d in differences) and any(d < -1e-10 for d in differences)

    for group in values.values():
        observed = [point for point in group if point["family"] not in ("OR", "OR-all")]
        bases = [point for point in observed if point["family"] in BASE]
        for point in group:
            point["pareto_primary"] = int(point in observed and not any(
                dominates(other, point, axes) for other in observed))
            point["pareto_with_costs"] = int(point in observed and not any(
                dominates(other, point, costs) for other in observed))
            point["base_pareto"] = int(point in bases and not any(dominates(other, point, axes)
                                                                 for other in bases))
            point["dominated_by_baseline"] = int(point in observed and any(
                dominates(other, point, costs) for other in bases))
            yield point


def reallocate_saved_witnesses(records, pairs):
    """Discrete lower bound for a mean-only cap using already evaluated actions."""
    actions = defaultdict(dict)
    for row in records:
        if (row["split"] != "explore" or not int(row["attainable"])
                or row["family"] not in (*FIXED, "OR")):
            continue
        key = row["w"], row["seed"]
        occupied = round(2 * float(row["overlap"]))
        met = int(row["met"])
        actions[key][occupied] = max(met, actions[key].get(occupied, -1))
    reference = defaultdict(list)
    for row in pairs:
        if row["contrast"] == "premise" and int(row["attainable"]):
            reference[row["w"], row["budget"]].append(row)
    for (w, budget), rows in reference.items():
        n = len(rows)
        fixed_met = totals(rows, "baseline_met")
        fixed_slots = round(2 * totals(rows, "baseline_overlap"))
        nominal_slots = 2 * int(budget) * n
        ceiling = max(fixed_slots, nominal_slots)
        best = {0: 0}
        for row in rows:
            next_best = {}
            for occupied, met in actions[w, row["seed"]].items():
                for previous, previous_met in best.items():
                    k = occupied + previous
                    if k <= ceiling:
                        next_best[k] = max(next_best.get(k, -1), met + previous_met)
            best = next_best
        for meaning, bound in (("nominal", nominal_slots), ("fixed_actual", fixed_slots)):
            k, met = max(((k, met) for k, met in best.items() if k <= bound),
                         key=lambda point: (point[1], -point[0]))
            yield dict(cell=rows[0]["cell"], w=w, budget=budget, n=n, meaning=meaning,
                       fixed_overlap=fixed_slots / (2 * n), mean_ceiling=bound / (2 * n),
                       witness_overlap=k / (2 * n), fixed_met=fixed_met / n,
                       witness_met=met / n, gain_lower_bound=(met - fixed_met) / n)


def rescore_mean_budget(records, meta):
    """Select with train mean resource constraints while retaining a per-cutover Omax."""
    grouped = defaultdict(list)
    cases = defaultdict(dict)
    for original in records:
        if original["family"] not in (*BASE, "M2"):
            continue
        row = dict(original, attainable=int(original["attainable"]))
        for field in (*SCORE_FIELDS, *RESOURCE_FIELDS, "loss"):
            row[field] = float(original[field])
        w, action = row["w"], (row["family"], row["knobs"])
        if row["split"] == "train":
            grouped[w, action].append(row)
        else:
            cases[w, row["seed"]][action] = row
    for w in {key[0] for key in grouped}:
        points = {action: avg(rows) for (window, action), rows in grouped.items() if window == w}
        methods = {action: point for action, point in points.items() if action[0] == "M2"}
        if not methods:
            continue
        baselines = {action: point for action, point in points.items() if action[0] in BASE}
        for budget in BUDGETS:
            action = max((a for a in methods if methods[a]["overlap"] <= budget),
                         key=lambda a: rank(methods[a]))
            alpha_base, beta_base, alpha = matched_baseline(baselines, methods[action]["overlap"])
            strongest = max((a for a in baselines if baselines[a]["overlap"] <= budget),
                            key=lambda a: rank(baselines[a]))
            rows = [pair_row(rows[action], mixed_row(rows[alpha_base], rows[beta_base], alpha),
                             rows[strongest], budget, "M2_mean")
                    for (window, _), rows in cases.items() if window == w]
            for population, subset in (("attainable", [r for r in rows if r["attainable"]]),
                                       ("unattainable", [r for r in rows if not r["attainable"]])):
                if subset:
                    yield summary_group(subset, meta, len(rows), population)


def regional_summary(summary, meta):
    buckets = defaultdict(list)
    for row in summary:
        if row["contrast"] == "premise" and row["population"] == "attainable":
            for key in ("all", row["region"], "reviewer" if row["reviewer"] else "other"):
                buckets[key, row["w"], "all"].append(row)
                buckets[key, row["w"], format(row["cv"], "g")].append(row)
    total_pairs = meta["seed_counts"]
    output = []
    for (region, w, cv), rows in sorted(buckets.items()):
        by_cell = defaultdict(list)
        for row in rows:
            by_cell[row["cell"]].append(row)
        cells = tuple(by_cell)
        loss = tuple(cell for cell in cells if any(r["strongest_loss"] >= .5 for r in by_cell[cell]))
        fixed_loss = tuple(cell for cell in cells if any(r["baseline_loss"] >= .5 for r in by_cell[cell]))
        weak = tuple(cell for cell in loss if all(r["gain_mean"] < .5 for r in by_cell[cell]))
        fixed_weak = tuple(cell for cell in fixed_loss if all(r["gain_mean"] < .5 for r in by_cell[cell]))
        counts = dict(region=region, w=w, cv=cv, cells=len(cells),
                      loss_cells=len(loss), low_oracle_cells=len(weak),
                      fixed_loss_cells=len(fixed_loss), fixed_low_oracle_cells=len(fixed_weak),
                      eligible_seed_pairs=sum(total_pairs[c][0] for c in cells),
                      excluded_seed_pairs=sum(total_pairs[c][1] - total_pairs[c][0] for c in cells),
                      oracle_clear_count=sum(r["gain_mean"] >= .5 for r in rows), budget_cell_count=len(rows))
        methods = [r for r in summary if r["w"] == w and r["cell"] in cells
                   and r["population"] == "attainable" and r["contrast"] in METHODS]
        for family in METHODS:
            relevant = [r for r in methods if r["contrast"] == family and r["baseline_loss"] >= .5]
            counts[f"{family}_loss_cells"] = len({r["cell"] for r in relevant})
            counts[f"{family}_positive_cells"] = len({r["cell"] for r in relevant if r["ci_lo"] > 0})
            counts[f"{family}_direct_pass_cells"] = len({r["cell"] for r in relevant if r["pass_direct"]})
        output.append(counts)
    return output


def analyze(roots, out):
    out.mkdir(parents=True, exist_ok=True)
    cell_paths = {}
    excluded = []
    for root in roots:
        for path in sorted((root / "cells").glob("*/done.json")):
            stats = json.loads(path.read_text())
            cell_paths[stats["cell"]] = path, stats
    all_summary, all_frontiers, all_mechanism, timing = [], [], [], []
    mean_oracle, mean_methods = [], []
    seed_counts = {}
    audits = defaultdict(int)
    for cell, (path, meta) in cell_paths.items():
        timing.append(meta)
        records = read_csv(path.with_name("arms.csv"))
        rows = read_csv(path.with_name("pairs.csv"))
        runs = read_csv(path.with_name("oracle.csv"))
        seed_counts[cell] = (sum(int(row["attainable"]) for row in runs), len(runs))
        audits["explore_seed_pairs"] += len(runs)
        audits["eligible_seed_pairs"] += seed_counts[cell][0]
        audits["oracle_unique_routes"] += sum(int(row["unique_routes"]) for row in runs)
        audits["oracle_visited_routes"] += sum(int(row["visited_routes"]) for row in runs)
        audits["slot_runs"] += meta["slot_runs"]
        groups = defaultdict(list)
        control = {(r["split"], r["seed"], r["w"]): r for r in records if r["family"] == "CONTROL"}
        for r in records:
            reference = control[r["split"], r["seed"], r["w"]]
            assert float(r["loss"]) == int(reference["met"]) - int(r["met"])
            assert all(r[k] == reference[k] for k in ("offered", "rival_offered", "be_offered_bytes"))
            audits["arm_rows_checked"] += 1
        oracle = {(row["w"], row["seed"], row["budget_membership"]): row for row in records
                  if row["family"] == "OR"}
        for r in records:
            if r["split"] != "explore" or r["family"] in ("OR", "CONTROL", "OR-all", "B1"):
                continue
            for budget in (2, 5, 10, 20, 40):
                if float(r["overlap"]) <= budget:
                    assert int(oracle[r["w"], r["seed"], str(budget)]["met"]) >= int(r["met"])
                    audits["oracle_budget_checks"] += 1
        for r in rows:
            assert abs(float(r["gain"]) - (float(r["method_met"]) - float(r["baseline_met"]))) < 1e-8
            assert abs(float(r["gain"]) - (float(r["baseline_loss"]) - float(r["method_loss"]))) < 1e-8
            assert all(abs(float(r[f"baseline_{field}"]) - float(r[f"method_{field}"])) < 1e-8
                       for field in ("offered", "rival_offered", "be_offered_bytes"))
            groups[r["w"], r["budget"], r["contrast"]].append(r)
            audits["pair_rows_checked"] += 1
        all_frontiers.extend(frontier_rows(records, meta))
        mean_oracle.extend(reallocate_saved_witnesses(records, rows))
        mean_methods.extend(rescore_mean_budget(records, meta))
        for values in groups.values():
            for pop, subset in (("attainable", [row for row in values if int(row["attainable"])]),
                                ("unattainable", [row for row in values if not int(row["attainable"])])):
                if subset:
                    result = summary_group(subset, meta, len(values), pop)
                    all_summary.append(result)
                    if pop == "attainable" and (result["contrast"] == "M1_vs_fixed"
                                                 or result["contrast"].endswith("_same_knobs")):
                        all_mechanism.append(result)
                elif pop == "attainable" and int(values[0]["budget"]) == 2 and values[0]["contrast"] == "premise":
                    excluded.append(dict(cell=cell, w=values[0]["w"], seeds=len(values), **{
                        k: meta[k] for k in ("region", "reviewer", "cv", "hold", "x", "load", "rivals", "profile")}))
    write_csv(out / "manifest.csv", timing)
    write_csv(out / "summary.csv", all_summary)
    write_csv(out / "regions.csv", regional_summary(all_summary, dict(seed_counts=seed_counts)))
    write_csv(out / "frontier.csv", all_frontiers)
    write_csv(out / "mechanism.csv", all_mechanism)
    write_csv(out / "mean_oracle_lower_bound.csv", mean_oracle)
    write_csv(out / "mean_budget.csv", mean_methods)
    write_csv(out / "all_unattainable_cells.csv", excluded)
    (out / "audit.json").write_text(json.dumps(dict(cells=len(cell_paths), **audits), indent=2) + "\n")
    print(dict(cells=len(cell_paths), **audits), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", type=Path, nargs="+")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    analyze(args.roots, args.out)


if __name__ == "__main__":
    main()

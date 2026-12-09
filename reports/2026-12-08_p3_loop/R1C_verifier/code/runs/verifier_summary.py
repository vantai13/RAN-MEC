"""Paired bootstrap, exact decision headroom and competitor frontiers for R1C."""

import argparse
from collections import defaultdict
import csv
from pathlib import Path

import numpy as np

from runs.verifier_premise import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED, PROCEDURES, save_csv

DESIGN = ("regime", "generator", "variant", "load", "competitors", "profile", "speed_mps")
CELL = (*DESIGN, "window_ms", "family", "trigger", "parameter_ms", "receiver")
OBJECTIVES = ("loss", "loss_charged", "m10_lookback_loss", "trigger_window_loss")


def primary(row):
    return row["objective"] == ("loss_charged" if row["trigger"] == "mobility" else "loss")


def read_rows(paths):
    for path in paths:
        with path.open(newline="") as handle:
            yield from csv.DictReader(handle)


def collect(rows):
    groups = defaultdict(lambda: {"train": defaultdict(dict), "test": defaultdict(dict)})
    for row in rows:
        cell = tuple(row[field] for field in CELL)
        actions = groups[cell][row["split"]][int(row["seed"])]
        action = row["action"]
        if action in actions:
            raise ValueError(f"Duplicate decision: {cell}, {row['seed']}, {action}")
        actions[action] = row
    return groups


def action_order(action):
    return PROCEDURES.index(action) if action in PROCEDURES else int(action)


def service(row):
    prefix = "shared_" if "shared_competitor_offered" in row else ""
    if row["profile"] == "xr":
        return int(row[prefix + "competitor_met"]), int(row[prefix + "competitor_offered"])
    return int(row[prefix + "competitor_bytes"]), int(row[prefix + "competitor_offered_bytes"])


def fixed_action(train, objective):
    names = next(iter(train.values())).keys()
    return min(names, key=lambda action: (
        sum(int(actions[action][objective]) for actions in train.values()),
        -sum(service(actions[action])[0] for actions in train.values()),
        action_order(action),
    ))


def describe(values, sample, prefix):
    arr = np.asarray(values)
    lo, hi = np.quantile(arr[sample].mean(axis=1), (0.025, 0.975))
    return {f"{prefix}_{name}": float(value) for name, value in zip(
        ("mean", "median", "ci_low", "ci_high"), (arr.mean(), np.median(arr), lo, hi), strict=True)}


def summary_rows(groups):
    for key, data in sorted(groups.items()):
        common = dict(zip(CELL, key, strict=True))
        train, test = data["train"], data["test"]
        keys = sorted(test)
        names = next(iter(train.values())).keys()
        if set(train) & set(test) or any(rows.keys() != names for rows in (*train.values(), *test.values())):
            raise ValueError(f"Seed/action pairing broken: {key}")
        default = "0" if common["family"] == "timing" else "G1"
        sample = np.random.default_rng(BOOTSTRAP_SEED).integers(len(keys), size=(BOOTSTRAP_DRAWS, len(keys)))
        for objective in OBJECTIVES:
            if objective not in test[keys[0]][default]:
                continue
            fixed = fixed_action(train, objective)

            def hindsight(rows):
                return min(rows, key=lambda action: (int(rows[action][objective]), -service(rows[action])[0],
                                                     action_order(action)))

            seed_rows = []
            for seed in keys:
                rows = test[seed]
                h = hindsight(rows)
                d, f, b = (int(rows[name][objective]) for name in (default, fixed, h))
                if b > min(d, f):
                    raise AssertionError("Hindsight oracle violation")
                for name, row in rows.items():
                    if int(row["loss"]) != int(row["control_protected_met"]) - int(row["protected_met"]):
                        raise AssertionError("Cutover loss identity")
                    if int(row["waiting_loss"]) != (int(row["waiting_control_protected_met"])
                                                     - int(row["waiting_protected_met"])):
                        raise AssertionError("Waiting loss identity")
                sd, sf, sh = (service(rows[name]) for name in (default, fixed, h))
                if "shared_competitor_offered" in rows[default] and not sd[1] == sf[1] == sh[1]:
                    raise AssertionError("Shared competitor cohort changed")
                seed_rows.append(dict(**common, objective=objective, seed=seed, default=default, fixed=fixed,
                                      hindsight=h, default_loss=d, fixed_loss=f, hindsight_loss=b,
                                      v_hind=d-b, v_fixed=d-f, headroom=f-b,
                                      default_offered=int(rows[default]["protected_offered"]),
                                      fixed_offered=int(rows[fixed]["protected_offered"]),
                                      hindsight_offered=int(rows[h]["protected_offered"]),
                                      fixed_wait_offered=int(rows[fixed]["waiting_offered"]),
                                      fixed_wait_loss=int(rows[fixed]["waiting_loss"]),
                                      fixed_post_loss=int(rows[fixed]["loss"]),
                                      default_competitor=sd[0], default_competitor_offered=sd[1],
                                      fixed_competitor=sf[0], fixed_competitor_offered=sf[1],
                                      hindsight_competitor=sh[0], hindsight_competitor_offered=sh[1]))
            summary = dict(**common, objective=objective, test_seeds=len(keys), train_seeds=len(train),
                           default=default, fixed=fixed, weight=test[keys[0]][fixed]["weight"],
                           c_ctrl_certified=test[keys[0]][fixed]["c_ctrl_certified"],
                           attainable_seed_count=sum(test[seed][fixed]["load_attainable"] == "True" for seed in keys),
                           competitor_metric="XR frames" if common["profile"] == "xr" else "bytes")
            for field in ("default_loss", "fixed_loss", "hindsight_loss", "v_hind", "v_fixed", "headroom"):
                summary.update(describe([row[field] for row in seed_rows], sample, field))
            for field in ("default_offered", "fixed_offered", "hindsight_offered", "fixed_wait_offered",
                          "fixed_wait_loss", "fixed_post_loss", "default_competitor", "default_competitor_offered",
                          "fixed_competitor", "fixed_competitor_offered", "hindsight_competitor",
                          "hindsight_competitor_offered"):
                summary[field] = sum(row[field] for row in seed_rows)
            summary["headroom_ge_half"] = summary["headroom_mean"] >= 0.5
            summary["loss_cell"] = summary["fixed_loss_mean"] >= 0.5
            summary["relative_hindsight_gain"] = (summary["headroom_mean"] / summary["fixed_loss_mean"]
                                                  if summary["fixed_loss_mean"] > 0 else None)
            summary["fixed_post_loss_pp"] = 100 * summary["fixed_post_loss"] / summary["fixed_offered"]
            denominator = summary["fixed_offered"] + summary["fixed_wait_offered"] if (
                objective == "loss_charged" and common["trigger"] == "mobility") else summary["fixed_offered"]
            summary["fixed_charged_loss_pp"] = 100 * summary["fixed_loss_mean"] * len(keys) / denominator if (
                objective in ("loss", "loss_charged") and denominator) else None
            offered = summary["fixed_competitor_offered"]
            summary["hindsight_competitor_delta_pp"] = 100 * (
                summary["hindsight_competitor"] - summary["fixed_competitor"]) / offered if offered else None
            summary["oracle_qualifies"] = (summary["loss_cell"] and summary["headroom_ge_half"]
                                           and summary["relative_hindsight_gain"] >= 0.20
                                           and summary["headroom_ci_low"] > 0)
            frontier = []
            for action in names:
                pairs = [test[seed][action] for seed in keys]
                competitors = [service(row) for row in pairs]
                post_offered = sum(int(row["protected_offered"]) for row in pairs)
                charged_offered = post_offered + sum(int(row["waiting_offered"]) for row in pairs) if (
                    objective == "loss_charged" and common["trigger"] == "mobility") else post_offered
                frontier.append(dict(**common, objective=objective, action=action,
                                     mean_loss=float(np.mean([int(row[objective]) for row in pairs])),
                                     protected_offered=post_offered,
                                     post_loss_pp=100 * sum(int(row["loss"]) for row in pairs) / post_offered
                                     if post_offered else None,
                                     objective_loss_pp=100 * sum(int(row[objective]) for row in pairs) / charged_offered
                                     if objective in ("loss", "loss_charged") and charged_offered else None,
                                     competitor_delivered=sum(x for x, _ in competitors),
                                     competitor_offered=sum(n for _, n in competitors),
                                     competitor_delta_pp=100 * (sum(x for x, _ in competitors)
                                                                - summary["fixed_competitor"]) / offered
                                     if offered else None,
                                     seeds=len(keys),
                                     optimal_seeds=sum(int(row[objective]) == seed_row["hindsight_loss"]
                                                       for row, seed_row in zip(pairs, seed_rows, strict=True))))
            for row in frontier:
                row["pareto"] = not any(
                    other["mean_loss"] <= row["mean_loss"]
                    and other["competitor_delivered"] >= row["competitor_delivered"]
                    and (other["mean_loss"], other["competitor_delivered"])
                    != (row["mean_loss"], row["competitor_delivered"])
                    for other in frontier)
            yield summary, seed_rows, frontier


def regions(rows):
    groups = defaultdict(list)
    for row in rows:
        if not primary(row):
            continue
        for axis in ("all", "generator", "load", "competitors", "profile", "speed_mps", "window_ms",
                     "parameter_ms", "profile_speed"):
            value = (row["profile"] + " / " + row["speed_mps"] if axis == "profile_speed"
                     else row.get(axis, "all"))
            control = "control" if row["generator"] in ("G2", "G5") else "mechanism"
            groups[control, row["family"], row["trigger"], row["receiver"], axis, value].append(row)
    for key, cells in sorted(groups.items()):
        out = dict(zip(("source", "family", "trigger", "receiver", "axis", "region"), key, strict=True))
        yield dict(**out, cells=len(cells), below_half=sum(not c["headroom_ge_half"] for c in cells),
                   loss_cells=sum(c["loss_cell"] for c in cells),
                   negative_fixed_cells=sum(c["fixed_loss_mean"] < 0 for c in cells),
                   oracle_qualifies=sum(c["oracle_qualifies"] for c in cells),
                   headroom_mean=float(np.mean([c["headroom_mean"] for c in cells])),
                   fixed_loss_mean=float(np.mean([c["fixed_loss_mean"] for c in cells])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = read_rows(sorted(path for folder in args.inputs for path in folder.glob("*.csv")))
    results = list(summary_rows(collect(rows)))
    if not results:
        raise ValueError("No simulation rows")
    args.out.mkdir(parents=True, exist_ok=True)
    save_csv(args.out / "cells.csv", [row for row, _, _ in results])
    save_csv(args.out / "pairs.csv", [row for _, rows, _ in results for row in rows])
    save_csv(args.out / "frontier.csv", [row for _, _, rows in results for row in rows])
    save_csv(args.out / "regions.csv", list(regions(row for row, _, _ in results)))
    for field in OBJECTIVES:
        for family in ("timing", "procedure"):
            for receiver in ("unordered", "in_order"):
                cells = [row for row, _, _ in results if row["objective"] == field and row["family"] == family
                         and row["receiver"] == receiver and row["generator"] not in ("G2", "G5")]
                if cells:
                    print(field, family, receiver, "H<0.5", sum(not row["headroom_ge_half"] for row in cells),
                          "/", len(cells), "loss cells", sum(row["loss_cell"] for row in cells),
                          "oracle qualifies", sum(row["oracle_qualifies"] for row in cells), flush=True)


if __name__ == "__main__":
    main()

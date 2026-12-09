"""Score fixed-window paired results and export cell and region diagnostics."""
import argparse
import csv
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean, median

import numpy as np

from runs.r2c import read_csv, selected_train

N_BOOTSTRAP = 2000
ESTIMATES = ("mean", "p25", "granted")
DIMENSIONS = ("regime", "load", "rivals", "fps", "ratio", "gop", "rtt", "window")


def lines(path):
    numbers = ("seed", "attainable", "protected_n", "met", "usable", "rival_n", "rival_met",
               "be_offered", "be_delivered", "protected_bytes", "state_bytes",
               "encoded_bytes", "source_expired", "oracle_upper", "rate_error_bytes",
               "pli", "idrs", "refresh_frames", "cap_misses", "pre_n", "pre_met", "pre_usable")
    out = defaultdict(lambda: defaultdict(dict))
    for row in read_csv(path):
        for n in numbers:
            row[n] = int(row[n])
        for n in ("break_ms", "capacity_variance"):
            row[n] = float(row[n])
        key = row["cell"], row["window"]
        panel = out[key][row["seed"]]
        if row["arm"] in panel:
            raise ValueError((key, row["seed"], row["arm"]))
        panel[row["arm"]] = row
    return out


def identity(panel):
    exemplar = next(iter(next(iter(panel.values())).values()))
    return {name: exemplar[name] for name in ("cell", *DIMENSIONS)}


def paired_ci(values, salt):
    if not values:
        return float("nan"), float("nan")
    digest = sha256(str(salt).encode()).digest()
    rng = np.random.default_rng(27183 + int.from_bytes(digest[:4], "little"))
    series = np.asarray(values)
    resamples = rng.integers(0, len(series), size=(N_BOOTSTRAP, len(series)))
    return tuple(np.quantile(series[resamples].mean(axis=1), (0.025, 0.975)))


def field(panel, group):
    return next((name for name in panel if family_name(name) == group), None)


def family_name(name):
    return name.split("-", 1)[0].split("+", 1)[0]


def rivals(rows):
    n = sum(r["rival_n"] for r in rows)
    return 100 * sum(r["rival_met"] for r in rows) / n


def background(rows):
    n = sum(r["be_offered"] for r in rows)
    return 100 * sum(r["be_delivered"] for r in rows) / n if n else 0.0


def comparisons(panel, names):
    columns = list(zip(*([row[n] for n in names] for row in panel), strict=True))
    out = []
    for name, rows in zip(names, columns, strict=True):
        out.append(dict(arm=name, usable=mean(r["usable"] for r in rows),
                        met=mean(r["met"] for r in rows), rival_pp=rivals(rows),
                        be_pp=background(rows), be_bytes=mean(r["be_delivered"] for r in rows),
                        cohort_bytes=mean(r["protected_bytes"] for r in rows),
                        encoded_bytes=mean(r["encoded_bytes"] for r in rows),
                        state_bytes=mean(r["state_bytes"] for r in rows),
                        break_ms=mean(r["break_ms"] for r in rows)))
    return out


def merged(premise, methods, key):
    # Both stages used the very same releases, RF trace, load, and rivals.
    p = premise[key]
    if key not in methods:
        return p
    m = methods[key]
    assert p.keys() == m.keys()
    out = {}
    for seed, row in p.items():
        other = m[seed]
        one = row["B0"]
        for item in other.values():
            for label in ("protected_n", "rival_n", "be_offered", "attainable", "oracle_upper"):
                assert item[label] == one[label], (key, seed, label)
        out[seed] = row | other
    return out


def score_cells(premise, train, methods, method_train):
    premises, detail, arm_means, frontiers, mechanism = [], [], [], [], []
    for key, raw in premise.items():
        joint = merged(premise, methods, key)
        n_all = len(joint)
        eligible = [row for row in joint.values() if row["B0"]["attainable"]]
        ids = identity(joint)
        if not eligible:
            premises.append(dict(**ids, n=n_all, n_attainable=0))
            continue
        example = eligible[0]
        cold = [row["B0"] for row in eligible]
        c = [row["CTL"] for row in eligible]
        assert all(all(r["rate_error_bytes"] == 0 for r in row.values()) for row in eligible)
        select = train.get(key, {})
        primary = select["incumbent"].name if "incumbent" in select else field(example, "B1")
        marked = method_train.get(key, {}).get("incumbent+PSI")
        marked = marked.name if marked is not None and marked.name in example else None
        warm = [row[primary] for row in eligible]
        best_usable = mean(r["usable"] for r in warm)
        control_usable = mean(r["usable"] for r in c)
        cold_met_loss = mean(x["met"] - y["met"] for x, y in zip(c, cold, strict=True))
        cold_use_loss = mean(x["usable"] - y["usable"] for x, y in zip(c, cold, strict=True))
        baseline_loss = control_usable - best_usable
        deltas = [(x["usable"] - y["usable"]) - (x["met"] - y["met"])
                  for x, y in zip(c, cold, strict=True)]
        lo, hi = paired_ci(deltas, (key, "delta"))
        delta_pre = mean((x["pre_usable"] - y["pre_usable"]) - (x["pre_met"] - y["pre_met"])
                         for x, y in zip(c, cold, strict=True))
        b1 = field({k: v for k, v in example.items() if "+" not in k}, "B1")
        b1delta = mean((x["usable"] - y[b1]["usable"]) - (x["met"] - y[b1]["met"])
                       for x, y in zip(c, eligible, strict=True))
        feasible_gap = mean(row["OR"]["usable"] - row[primary]["usable"] for row in eligible)
        upper_gap = mean(row["OR"]["oracle_upper"] - row[primary]["usable"] for row in eligible)
        assert feasible_gap >= 0 and upper_gap >= feasible_gap
        premises.append(dict(**ids, n=n_all, n_attainable=len(eligible), trained=int(bool(select)),
                             control_usable=control_usable, cold_met_loss=cold_met_loss,
                             cold_usable_loss=cold_use_loss, delta=mean(deltas), delta_median=median(deltas),
                             delta_ci_lo=lo, delta_ci_hi=hi, delta_pre=delta_pre,
                             delta_post=mean(deltas) - delta_pre, b1_delta=b1delta, incumbent=primary,
                             baseline_loss=baseline_loss, loss_cell=int(baseline_loss >= 0.5),
                             feasible_gap=feasible_gap, upper_gap=upper_gap))
        comparison_rows = comparisons(eligible, tuple(example))
        for row in comparison_rows:
            arm_means.append(dict(**ids, n_attainable=len(eligible), **row))
        if key not in methods:
            continue
        frontier_rows = {row["arm"]: row for row in comparison_rows if row["arm"].startswith(("M", "B"))}
        frontier = {name: objectives(row) for name, row in frontier_rows.items()}
        for name, point in frontier.items():
            dominates = [other for other, p in frontier.items() if other != name and pareto(p, point)]
            row = frontier_rows[name]
            frontiers.append(dict(**ids, n_attainable=len(eligible), **row,
                                  protected_loss=control_usable - row["usable"],
                                  rival_loss_pp=rivals(c) - row["rival_pp"],
                                  be_loss_pp=background(c) - row["be_pp"],
                                  on_frontier=int(not dominates), dominated_by=" ".join(dominates)))
        for name in example:
            if "~pair" in name or not name.startswith(("M1-", "M2-")):
                continue
            if name.startswith("M2-"):
                twin = name.split("+")[0].replace("M2-", "M1-", 1)
                if twin not in example:
                    twin += "~pair"
                if twin in example:
                    mechanism.append(compare_method(ids, eligible, name, twin, False,
                                                    control_usable, baseline_loss, bool(select)))
            candidates = (primary, marked) if name.startswith("M2") and marked else (primary,)
            for comp in dict.fromkeys((*candidates, "B0", b1,
                                       field({k: v for k, v in example.items() if "+" not in k}, "B2"))):
                detail.append(compare_method(ids, eligible, name, comp, comp in candidates,
                                             control_usable, baseline_loss, bool(select)))
    return premises, detail, arm_means, frontiers, mechanism


def objectives(row):
    return (row["usable"], row["rival_pp"], row["be_pp"], -row["cohort_bytes"],
            -row["state_bytes"], -row["break_ms"])


def pareto(a, b):
    return all(x >= y for x, y in zip(a, b, strict=True)) and a != b


def compare_method(ids, panel, name, comp, primary, control_usable, loss, trained):
    baseline = [row[comp] for row in panel]
    method = [row[name] for row in panel]
    differences = [m["usable"] - b["usable"] for m, b in zip(method, baseline, strict=True)]
    low, high = paired_ci(differences, (ids["cell"], ids["window"], name, comp))
    gain = mean(differences)
    loss_base = control_usable - mean(r["usable"] for r in baseline)
    relative = gain / loss_base if loss_base > 0 else float("nan")
    gap_rival = rivals(method) - rivals(baseline)
    gap_be = background(method) - background(baseline)
    cost = mean(m["protected_bytes"] - b["protected_bytes"]
                for m, b in zip(method, baseline, strict=True))
    copied = mean(m["state_bytes"] - b["state_bytes"]
                  for m, b in zip(method, baseline, strict=True))
    delay = mean(m["break_ms"] - b["break_ms"] for m, b in zip(method, baseline, strict=True))
    qualified = (trained and primary and loss >= 0.5 and gain >= 0.5 and relative >= 0.20
                 and low > 0 and min(gap_rival, gap_be) >= -1 and max(cost, copied, delay) <= 0)
    return dict(**ids, n_attainable=len(panel), method=name, baseline=comp, primary=int(primary),
                loss_cell=int(loss >= 0.5), baseline_loss=loss_base, method_loss=loss_base - gain,
                gain=gain, median=median(differences), ci_lo=low, ci_hi=high, relative=relative,
                rival_delta_pp=gap_rival, be_delta_pp=gap_be, cost_bytes=cost,
                state_bytes_delta=copied, break_ms_delta=delay, qualified=int(qualified),
                capacity_variance=mean(r["capacity_variance"] for r in method))


def group_regions(rows):
    for factor in (*DIMENSIONS, "all"):
        by_level = defaultdict(list)
        for r in rows:
            by_level[r[factor] if factor != "all" else "all"].append(r)
        for level, group in sorted(by_level.items()):
            viable = [r for r in group if r["n_attainable"]]
            loss = [r for r in viable if r["loss_cell"]]
            yield dict(factor=factor, level=level, cells=len(group), realistic=len(viable),
                       attainable_pairs=sum(r["n_attainable"] for r in group),
                       pairs=sum(r["n"] for r in group), loss_cells=len(loss),
                       weak_delta=sum(r["delta"] < 0.5 for r in viable),
                       b1_near_zero=sum(abs(r["b1_delta"]) < 0.5 for r in viable),
                       delta=mean(r["delta"] for r in viable) if viable else "",
                       delta_pre=mean(r["delta_pre"] for r in viable) if viable else "",
                       delta_post=mean(r["delta_post"] for r in viable) if viable else "",
                       l_met=mean(r["cold_met_loss"] for r in viable) if viable else "",
                       l_usable=mean(r["cold_usable_loss"] for r in viable) if viable else "",
                       near_feasible=sum(r["feasible_gap"] <= 0.5 for r in loss),
                       near_upper=sum(r["upper_gap"] <= 0.5 for r in loss))



def group_mechanism(comparisons, psi_pairs):
    """Descriptive tests of the preregistered variance and load predictions."""
    for estimate in ESTIMATES:
        base = [r for r in comparisons if r["method"].startswith(f"M1-{estimate}-")
                and family_name(r["baseline"]) == "B2"]
        for window in ("100", "200"):
            by_w = [r for r in base if r["window"] == window]
            if by_w:
                split = median(r["capacity_variance"] for r in by_w)
                for level, rows in (("lower", [r for r in by_w if r["capacity_variance"] <= split]),
                                    ("higher", [r for r in by_w if r["capacity_variance"] > split])):
                    if rows:
                        yield mechanism_row("M1 minus B2", estimate, window, level, rows)
            for level, condition in (("load<0.9", lambda x: x < 0.9), ("load>=0.9", lambda x: x >= 0.9)):
                rows = [r for r in psi_pairs if r["window"] == window and condition(float(r["load"]))
                        and r["method"].startswith(f"M2-{estimate}-")]
                if rows:
                    yield mechanism_row("M2 minus same M1", estimate, window, level, rows)


def mechanism_row(test, estimate, window, group, rows):
    return dict(test=test, estimate=estimate, window=window, group=group, cells=len(rows),
                attainable_pairs=sum(r["n_attainable"] for r in rows),
                gain=mean(r["gain"] for r in rows), positive_cells=sum(r["gain"] > 0 for r in rows),
                negative_cells=sum(r["gain"] < 0 for r in rows), ci_above_zero=sum(r["ci_lo"] > 0 for r in rows),
                rival_delta_pp=mean(r["rival_delta_pp"] for r in rows),
                be_delta_pp=mean(r["be_delta_pp"] for r in rows),
                cost_bytes=mean(r["cost_bytes"] for r in rows))

def write_csv(path, rows):
    rows = list(rows)
    fields = tuple(dict.fromkeys(k for row in rows for k in row))
    with path.open("x", newline="") as f:
        if fields:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--premise", type=Path, required=True)
    p.add_argument("--train", type=Path, required=True)
    p.add_argument("--methods", type=Path)
    p.add_argument("--method-train", type=Path)
    p.add_argument("--prefix", type=Path, required=True)
    args = p.parse_args()
    premise, train = lines(args.premise), selected_train(args.train)
    methods = lines(args.methods) if args.methods else {}
    methods_train = selected_train(args.method_train) if args.method_train else {}
    data, compare, arms, fronts, mechanism = score_cells(premise, train, methods, methods_train)
    regions = list(group_regions(data))
    outputs = {"cells": data, "regions": regions, "arms": arms}
    if methods:
        outputs.update(comparisons=compare, frontier=fronts, mechanism=mechanism,
                       mechanism_regions=group_mechanism(compare, mechanism))
    for name, rows in outputs.items():
        write_csv(args.prefix.with_name(f"{args.prefix.name}_{name}.csv"), rows)
    final = next(row for row in regions if row["factor"] == "all")
    print(json.dumps(final, sort_keys=True))
    if methods:
        gates = defaultdict(list)
        for row in compare:
            if row["primary"]:
                gates[row["cell"], row["window"], row["method"]].append(row["qualified"])
        print(json.dumps(dict(method_cells=len(methods), qualified_cells=len({
            (cell, window) for (cell, window, _), flags in gates.items() if all(flags)}),
            positive_primary_ci=sum(x["ci_lo"] > 0 for x in compare if x["primary"])), sort_keys=True))


if __name__ == "__main__":
    main()

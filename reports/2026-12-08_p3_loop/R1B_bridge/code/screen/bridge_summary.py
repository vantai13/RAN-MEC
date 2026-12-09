"""Summarize paired seed-level losses, gains and competitor outcomes."""

from argparse import ArgumentParser
from collections import defaultdict
from csv import DictReader, DictWriter
from functools import cache
from statistics import mean, median

import numpy as np

from bridge_experiment import FIELDS
from p3m.config import BOOTSTRAP_DRAWS, BOOTSTRAP_SEED


@cache
def bootstrap_indices(n):
    return np.random.default_rng(BOOTSTRAP_SEED).integers(n, size=(BOOTSTRAP_DRAWS, n))


def interval(values):
    draws = np.asarray(values)[bootstrap_indices(len(values))]
    return tuple(float(x) for x in np.quantile(draws.mean(axis=1), (.025, .975)))


def loss(row, suffix="p_met"):
    return int(row[f"control_{suffix}"]) - int(row[f"cutover_{suffix}"])


def observed(row, branch, key):
    return int(row[f"{branch}_{key}"])


def compare(pairs):
    baseline, method = zip(*pairs, strict=True)
    base_losses = [loss(row) for row in baseline]
    method_losses = [loss(row) for row in method]
    gain = [a - b for a, b in zip(base_losses, method_losses, strict=True)]
    lower, upper = interval(gain)
    offered = [int(row["cutover_p_offered"]) for row in baseline]
    rival = [int(row["cutover_c_met"]) for row in baseline]
    rival_method = [int(row["cutover_c_met"]) for row in method]
    rival_offered = [int(row["cutover_c_offered"]) for row in baseline]
    rival_gain = [m - b for b, m in zip(rival, rival_method, strict=True)]
    n = len(pairs)
    return dict(n=n, offered=sum(offered), base_loss=mean(base_losses), method_loss=mean(method_losses),
                base_loss_pp=100 * sum(base_losses) / sum(offered),
                method_loss_pp=100 * sum(method_losses) / sum(offered),
                base_p_met=mean(int(row["cutover_p_met"]) for row in baseline),
                method_p_met=mean(int(row["cutover_p_met"]) for row in method),
                base_control_p_met=mean(int(row["control_p_met"]) for row in baseline),
                method_control_p_met=mean(int(row["control_p_met"]) for row in method),
                mean_gain=mean(gain), median_gain=median(gain), ci_lo=lower, ci_hi=upper,
                relative_gain=(sum(gain) / sum(base_losses) if sum(base_losses) > 0 else None),
                gain_pp=100 * sum(gain) / sum(offered), rival_base_met=sum(rival) / n,
                rival_method_met=sum(rival_method) / n, rival_offered=sum(rival_offered),
                rival_gain_pp=100 * sum(rival_gain) / sum(rival_offered),
                rival_base_loss=mean(loss(row, "c_met") for row in baseline),
                rival_method_loss=mean(loss(row, "c_met") for row in method),
                base_arrival_loss=mean(loss(row, "p_arrival_met") for row in baseline),
                method_arrival_loss=mean(loss(row, "p_arrival_met") for row in method),
                base_m10_loss=mean(loss(row, "m10_p_met") for row in baseline),
                method_m10_loss=mean(loss(row, "m10_p_met") for row in method),
                base_cutover_urgent=sum(int(row["cutover_p_urgent"]) for row in baseline),
                base_cutover_dead=sum(int(row["cutover_p_dead"]) for row in baseline),
                base_cutover_omitted=sum(int(row["cutover_p_no_ingress"]) for row in baseline),
                method_cutover_urgent=sum(int(row["cutover_p_urgent"]) for row in method),
                method_cutover_dead=sum(int(row["cutover_p_dead"]) for row in method),
                method_cutover_omitted=sum(int(row["cutover_p_no_ingress"]) for row in method))


def write_csv(path, rows):
    rows = iter(rows)
    first = next(rows, None)
    if first is None:
        raise ValueError(f"No rows for {path}")
    with open(path, "x", newline="") as f:
        writer = DictWriter(f, fieldnames=list(first))
        writer.writeheader()
        writer.writerow(first)
        writer.writerows(rows)


def premise(source):
    keys = (*FIELDS, "window_ms")
    buckets = defaultdict(dict)
    with open(source, newline="") as file:
        for row in DictReader(file):
            key = tuple(row[k] for k in keys)
            slots = buckets[key].setdefault(int(row["seed"]), {})
            assert row["arm"] not in slots
            slots[row["arm"]] = row
    rows = []
    for key, seeds in sorted(buckets.items()):
        assert set(seeds) == set(range(28000, 28010)), (key, sorted(seeds))
        pairs = [(p["S0"], p["S2"]) for _, p in sorted(seeds.items())]
        rows.append(dict(zip(keys, key, strict=True), **compare(pairs)))
    return rows


def premise_regions(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[(row["generator"], row["window_ms"])].append(row)
    for (generator, window), items in sorted(groups.items()):
        values = [r["mean_gain"] for r in items]
        yield dict(generator=generator, window_ms=window, cells=len(items), seeds_per_cell=items[0]["n"],
                   mean_base_loss=mean(r["base_loss"] for r in items),
                   mean_tag_loss=mean(r["method_loss"] for r in items),
                   mean_gain=mean(values), median_cell_gain=median(values),
                   min_cell_gain=min(values), max_cell_gain=max(values),
                   noise_floor_cells=sum(r["base_loss"] < 0.5 for r in items),
                   gain_half_frame_cells=sum(v >= .5 for v in values),
                   positive_ci_cells=sum(r["ci_lo"] > 0 for r in items),
                   mean_rival_base_met=mean(r["rival_base_met"] for r in items),
                   mean_rival_tag_met=mean(r["rival_method_met"] for r in items),
                   mean_rival_delta_pp=mean(r["rival_gain_pp"] for r in items))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("cells")
    parser.add_argument("regions")
    args = parser.parse_args()
    rows = premise(args.source)
    write_csv(args.cells, rows)
    write_csv(args.regions, premise_regions(rows))


if __name__ == "__main__":
    main()

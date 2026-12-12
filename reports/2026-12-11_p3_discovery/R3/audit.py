"""Independent D3 rescore from arms.csv, with M-common rebuilt from CHOICES."""
import csv
import json
import math
from bisect import bisect_right
from collections import defaultdict
from dataclasses import replace
from functools import cache
from pathlib import Path
from statistics import mean

import numpy as np

from sim.p3m.radio import Radio


ROOT = Path(__file__).resolve().parent
D3 = Path.home() / "papers/r2/p3disc/D3"
ARMS = ("near_low", "near_high", "far_low", "far_high")
WITNESSES = ("S0331", "S0798", "S0004", "S0583")
SYMBOLS = {
    "DDDSU": ((0, 0, 0, 2, 14), (14, 14, 14, 10, 0)),
    "7DS2U": ((0,) * 7 + (4, 14, 14), (14,) * 7 + (6, 0, 0)),
    "6DS3U": ((0,) * 7 + (14, 14, 14), (14,) * 6 + (8, 0, 0, 0)),
}
RADIO_EDGES = (0, .25, .5, .75, 1, 1.25, 1.5, 2, math.inf)
GPU_EDGES = (0, .5, .75, 1, 1.25, 1.5, 2, 3, math.inf)


def read_csv(path):
    with path.open() as file:
        return list(csv.DictReader(file))


@cache
def service_profiles():
    observed = defaultdict(list)
    for row in read_csv(D3 / "inputs/smec_samples.csv"):
        if row["field"] == "inference" and int(row["frame_id"]) != 0:
            observed[int(row["contention_label"])].append(round(1000 * float(row["duration_ms"])))
    assert {key: len(values) for key, values in observed.items()} == dict.fromkeys((0, 20, 40, 60), 7196)
    return {key: mean(values) / 1e6 for key, values in observed.items()}


@cache
def radio_capacity(prbs, pattern, center_mcs, scs):
    masks = SYMBOLS[pattern]
    slot_seconds = .015 / scs
    mcs_values = range(max(0, center_mcs - 4), min(28, center_mcs + 4) + 1)
    capacity = []
    for mask, control_symbols in zip(masks, (0, 2), strict=True):
        radio = Radio("NR", prbs, mask, control_symbols=control_symbols, dmrs_re=12)
        bytes_per_slot = []
        for slot, symbols in enumerate(mask):
            config = replace(radio, dmrs_re=6) if control_symbols == 0 and 0 < symbols < 14 else radio
            bytes_per_slot.extend(config.capacities(mcs, config.symbols(slot))[-1] for mcs in mcs_values)
        capacity.append(mean(bytes_per_slot) / slot_seconds)
    return capacity


def m_common(row):
    site, quality = row["arm"].split("_")
    fps = int(row["fps"])
    video_bytes = round(int(row[f"{quality}_mbps"]) * 1e6 / (8 * fps))
    payload = (video_bytes, 5_000) if row["app"] == "AR" else (100, video_bytes)
    capacities = radio_capacity(int(row["prbs"]), row["tdd"], int(row["mcs"]), int(row["scs_khz"]))
    bg_fraction = float(row["bg"])
    bg = [bg_fraction * capacity for capacity in capacities]
    rates = [0.9 * capacity * max(1 / int(row["n_ue"]), 1 - traffic / capacity)
             for capacity, traffic in zip(capacities, bg, strict=True)]
    rho_ul, rho_dl = [(fps * size + traffic) / (.9 * capacity)
                      for size, traffic, capacity in zip(payload, bg, capacities, strict=True)]
    rtt_ms = float(row[f"rtt_{site}_ms"])
    service_s = service_profiles()[0 if site == "far" else int(row["stress"])]
    jobs_s = 0 if site == "far" else float(row["gpu_bg"])
    rho_gpu = (fps + jobs_s) * service_s
    gpu_ms = 1000 * service_s / (1 - rho_gpu) if rho_gpu < 1 else math.inf
    mean_ms = 1000 * sum(size / rate for size, rate in zip(payload, rates, strict=True)) + rtt_ms + gpu_ms
    result = dict(m_mean=mean_ms, m_miss=int(mean_ms > int(row["deadline_ms"])),
                  rho_ul=rho_ul, rho_dl=rho_dl, rho_radio=max(rho_ul, rho_dl), rho_gpu=rho_gpu)
    for key, value in result.items():
        assert math.isclose(value, float(row[key]), rel_tol=1e-11, abs_tol=1e-11), (row["id"], key, value, row[key])
    return result


def regret(arms, options, decision):
    first, second = (arms[key] for key in options)
    assert first["n_sessions"] == second["n_sessions"] and first["offered"] == second["offered"]
    winner = max(int(first["met"]), int(second["met"]))
    return (winner - int(arms[decision]["met"])) / (4 * int(first["n_sessions"]))


def decisions(arms, means=None):
    if means is None:
        means = {arm: float(row["m_mean"]) for arm, row in arms.items()}
    quality = "high" if int(arms["near_low"]["offered_high"]) else "low"
    site_options = (f"near_{quality}", f"far_{quality}")
    site = min(site_options, key=means.__getitem__)
    quality_options = ("near_low", "near_high")
    quality = "near_high" if means["near_high"] <= int(arms["near_high"]["deadline_ms"]) else "near_low"
    return dict(site_m=site, quality_m=quality, site_regret_fps=regret(arms, site_options, site),
                quality_regret_fps=regret(arms, quality_options, quality))


def miss_error(row):
    return 100 * (float(row["m_miss"]) - (1 - int(row["met"]) / int(row["offered"])))


def oof(rows, folds, metric, axes):
    keys = [tuple(bisect_right(edges, float(row[name])) - 1 for name, edges in axes) for row in rows]
    errors = np.array([miss_error(row) if metric == "miss_error" else row[metric] for row in rows])
    prediction = np.empty_like(errors)
    fallback = 0
    for fold in range(4):
        train = folds != fold
        train_average = errors[train].mean()
        groups = defaultdict(list)
        for index in np.flatnonzero(train):
            groups[keys[index]].append(errors[index])
        for index in np.flatnonzero(~train):
            bucket = groups.get(keys[index])
            fallback += bucket is None
            prediction[index] = np.mean(bucket) if bucket is not None else train_average
    return dict(n=len(rows), fallback=fallback, mae=float(np.mean(abs(errors - prediction))),
                r2=float(1 - np.sum((errors - prediction) ** 2) / np.sum((errors - errors.mean()) ** 2)))


def binning(near_offered, by_regime):
    sobol = [row for row in near_offered if row["panel"] == "sobol"]
    folds = np.random.default_rng(73401).permutation(len(sobol)) % 4
    stable = np.array([stable_arm(row) for row in sobol])
    stable_all = np.array([all(map(stable_arm, by_regime[row["id"]].values())) for row in sobol])
    axes = (("rho_radio", RADIO_EDGES), ("rho_gpu", GPU_EDGES))
    scores = {"full_" + metric: oof(sobol, folds, metric, axes)
              for metric in ("miss_error", "site_regret_fps", "quality_regret_fps")}
    scores["full_miss_error_gpu_only"] = oof(sobol, folds, "miss_error", axes[1:])
    for name, mask in (("near_offered", stable), ("all_arms", stable_all)):
        selected = [row for row, keep in zip(sobol, mask, strict=True) if keep]
        scores["stable_" + name] = {
            **oof(selected, folds[mask], "miss_error", axes),
            "apps": sorted({row["app"] for row in selected}),
        }
    return scores


def stable_arm(row):
    return max(float(row["rho_radio"]), float(row["rho_gpu"])) < 1


def probe_difference():
    data = json.loads((D3 / "raw/diagnostics/paired_counts.json").read_text())
    sample = [dict(zip(data["cols"], row, strict=True)) for row in data["data"]
              if row[:2] == ["S0798", "near_low"]]
    def count(key):
        return sum(row[key] for row in sample)
    return dict(n=len(sample), offered=count("offered"), on_miss=count("harq_on_miss"),
                off_miss=count("harq_off_miss"),
                effect_pp=100 * (count("harq_off_miss") - count("harq_on_miss")) / count("offered"))


def case_window_totals():
    groups = defaultdict(list)
    for row in read_csv(ROOT / "transient_windows.csv"):
        if row["cohort_s"] == "64":
            groups[(row["id"], row["arm"])].append({k: int(row[k]) for k in (
                "second", "offered", "met", "gpu_ingress", "gpu_wait_sum_us", "ul_complete", "ul_latency_sum_us")})
    results = {}
    for (case, arm), rows in groups.items():
        def window(start, end):
            values = [row for row in rows if start <= row["second"] <= end]
            def ratio(sum_key, count_key):
                n = sum(row[count_key] for row in values)
                return sum(row[sum_key] for row in values) / n / 1000 if n else None
            met = sum(row["met"] for row in values)
            return dict(met=met, fps=met / len(values), gpu_wait_ms=ratio("gpu_wait_sum_us", "gpu_ingress"),
                        ul_latency_ms=ratio("ul_latency_sum_us", "ul_complete"))
        results[f"{case}_{arm}"] = dict(
            **{f"s{start}_{end}": window(start, end) for start, end in ((1, 1), (1, 4), (1, 16), (17, 64), (49, 64), (1, 64))},
            last_met_second=max((row["second"] for row in rows if row["met"]), default=None),
        )
    return results


def main():
    all_rows = read_csv(D3 / "results/arms.csv")
    by_regime = defaultdict(dict)
    for row in all_rows:
        regime = by_regime[row["id"]]
        assert row["arm"] not in regime
        regime[row["arm"]] = row
        assert int(row["offered"]) == sum(int(row[key]) for key in ("complete", "lost_ul", "lost_dl", "censored"))
        assert 0 <= int(row["met"]) <= int(row["complete"])
    near_offered = []
    for case in sorted(by_regime):
        arms = by_regime[case]
        assert set(arms) == set(ARMS)
        row = arms["near_high" if int(arms["near_low"]["offered_high"]) else "near_low"]
        near_offered.append({**row, **decisions(arms)})
    witnesses = {}
    for case in WITNESSES:
        predictions = {arm: m_common(by_regime[case][arm]) for arm in ARMS}
        witness = decisions(by_regime[case], {arm: calc["m_mean"] for arm, calc in predictions.items()})
        witnesses[case] = {**witness, "arms": predictions}
    r2 = binning(near_offered, by_regime)
    grid = [row for row in near_offered if row["panel"] == "grid"]
    xr = [row for row in near_offered if row["app"] == "XR"]
    def double_null(rows):
        return sum(row["site_regret_fps"] == row["quality_regret_fps"] == 0 for row in rows)
    valid_excess = [row for row in near_offered if math.isfinite(float(row["tail_excess"]))]
    zero_xr = sum(all(int(arm["met"]) == 0 for arm in by_regime[row["id"]].values()) for row in xr)
    zero_grid = sum(int(row["met"]) == 0 for row in grid)
    values = {"D3-Q1": witnesses["S0331"]["quality_regret_fps"],
              "D3-S1": witnesses["S0798"]["site_regret_fps"],
              "D3-E1": miss_error(next(row for row in near_offered if row["id"] == "S0004")),
              "D3-E2": miss_error(next(row for row in near_offered if row["id"] == "S0583")),
              "D3-H1": None, "D3-R1": r2["full_miss_error"]["r2"],
              "D3-N1": double_null(xr), "D3-N2": double_null(grid),
              "D3-N3": sum(float(row["tail_excess"]) > 0 for row in valid_excess)}
    ledger = read_csv(ROOT.parent / "D3/PHENOMENA.csv")
    assert set(values) == {row["id"] for row in ledger}
    with (ROOT / "phenomena_rescore.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(("id", "d3_value", "review_value_from_arms", "unit", "verdict"))
        for row in ledger:
            value = values[row["id"]]
            verdict = "NOT RECOMPUTABLE" if value is None else (
                "MATCH" if math.isclose(float(row["value"]), value, abs_tol=1e-10) else "MISMATCH")
            writer.writerow((row["id"], row["value"], value, row["unit"], verdict))
            print(row["id"], row["value"], value, row["unit"], verdict)
    grid_corner = {row["id"]: float(row["completed_p99"]) for row in grid if row["id"] in {"G00", "G88"}}
    best_excess = max(valid_excess, key=lambda row: float(row["tail_excess"]))
    output = dict(regimes=len(by_regime), arms=len(all_rows), m_common=witnesses, oof=r2,
                  smec_service_ms={level: t * 1000 for level, t in service_profiles().items()},
                  xr=dict(zero_all_arms=zero_xr, n=len(xr), near_offered=sum(int(row["offered"]) for row in xr),
                          near_rho_gpu_min=min(float(row["rho_gpu"]) for row in xr),
                          near_rho_gpu_max=max(float(row["rho_gpu"]) for row in xr)),
                  grid=dict(zero_near_offered=zero_grid, n=len(grid),
                            near_offered=sum(int(row["offered"]) for row in grid),
                            precise=sum(int(row["precision_all"]) for row in grid),
                            rho_radio=[min(float(row["rho_radio"]) for row in grid),
                                       max(float(row["rho_radio"]) for row in grid)],
                            rho_gpu=[min(float(row["rho_gpu"]) for row in grid),
                                     max(float(row["rho_gpu"]) for row in grid)],
                            survivor_p99_ms=grid_corner, g00_near_low_met=int(by_regime["G00"]["near_low"]["met"])),
                  tail_excess=dict(evaluable=len(valid_excess), survivor_frames=sum(int(row["complete"]) for row in near_offered),
                                   max_ms=float(best_excess["tail_excess"]), max_id=best_excess["id"]),
                  probe=probe_difference(), windows_64=case_window_totals())
    # Infinity is meaningful for M-common overload. Serialize it as an explicit string.
    for witness in witnesses.values():
        for row in witness["arms"].values():
            if row["m_mean"] == math.inf:
                row["m_mean"] = "+inf"
    encoded = json.dumps(output, indent=2, allow_nan=False)
    (ROOT / "audit.json").write_text(encoded + "\n")
    print(encoded)


if __name__ == "__main__":
    main()

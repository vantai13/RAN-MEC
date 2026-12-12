"""Independent D3c rescore for Doan Van Tai, Codex, 11/12/2026, brief R5_review_D3c."""
import csv
import hashlib
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ARMS = ("near_low", "near_high", "far_low", "far_high")
AXIS = tuple(range(30, 131, 10))
FINE = tuple(range(90, 111, 2))
WINDOW = 64
CROSS = ("A030060", "G030110")


def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def unique(rows, key):
    indexed = {key(row): row for row in rows}
    assert len(rows) == len(indexed)
    return indexed


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(root, grid, design):
    expected = {f"{app}{r:03}{g:03}" for app in ("A", "G") for r in AXIS for g in AXIS}
    expected |= {f"{app}{axis}{v:03}" for app in ("A", "G") for axis in ("R", "U") for v in FINE}
    expected |= {"X0003", "X0026"}
    assert grid.keys() == design.keys() == expected
    feasible = {cell for cell, d in design.items() if d["feasible"] == "1"}
    assert len(feasible) == 147
    assert {i for i, g in grid.items() if g["status"] == "scored"} == feasible
    assert {i for i, g in grid.items() if g["status"] == "infeasible"} == expected - feasible
    assignment = unique(read(root / "results/assignment.csv"), lambda x: (x["shard"], x["cell"]))
    manifest = unique(read(root / "results/manifest.csv"), lambda x: x["server"])
    primaries = {}
    for server, row in manifest.items():
        out = root / row["path"]
        assert row["exit_code"] == (out / "exit_code.txt").read_text().strip() == "0"
        primary, cross = set(row["primary_cells"].split()), set(row["check_cells"].split())
        assert not primary & cross
        assert cross == (set() if server == "laptop" else set(CROSS))
        assert {p.stem for p in (out / "cells").glob("*.npz")} == primary | cross
        assert int(row["n_cells"]) == len(primary | cross)
        assert primary == {i for (s, i), a in assignment.items()
                           if s == row["shard"] and a["role"] == "primary"}
        assert cross == {i for (s, i), a in assignment.items()
                         if s == row["shard"] and a["role"] == "cross_check"}
        for cell in primary:
            assert cell not in primaries and grid[cell]["server"] == server
            primaries[cell] = out / "cells" / f"{cell}.npz"
    assert set(primaries) == feasible
    return primaries, manifest


def cross_check(root, primaries, manifest):
    rows = unique(read(root / "results/cross_server.csv"), lambda x: (x["cell"], x["server"]))
    assert set(rows) == {(i, s) for i in CROSS for s in manifest if s != "laptop"}
    for (cell, server), row in rows.items():
        duplicate = root / manifest[server]["path"] / "cells" / f"{cell}.npz"
        assert sha(primaries[cell]) == row["primary_sha256"]
        assert sha(duplicate) == row["duplicate_sha256"]
        with np.load(primaries[cell]) as a, np.load(duplicate) as b:
            for key in ("seeds", "arms", "fields", "session"):
                np.testing.assert_array_equal(a[key], b[key])
            assert len(a["seeds"]) == int(row["n_sessions"])
            a_rec, b_rec = (json.loads(str(x["record"])) for x in (a, b))
        diffs = compare_records(a_rec, b_rec)
        assert len(diffs) == int(row["metric_float_differences"])
        assert max(diffs, default=0.) == float(row["max_abs_difference"])
    print("PASS 6 cross-checks: exact seeds, fields, arms and session arrays; SHA digests match.")


def compare_records(a, b):
    if isinstance(a, dict):
        assert a.keys() == b.keys()
        return [d for key in a for d in compare_records(a[key], b[key])]
    if isinstance(a, list):
        return [d for x, y in zip(a, b, strict=True) for d in compare_records(x, y)]
    if isinstance(a, float) and math.isnan(a):
        assert math.isnan(b)
    elif a != b:
        assert isinstance(a, float) and math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)
        return [abs(a - b)]
    return []


def service_means(path):
    samples = defaultdict(list)
    for row in read(path):
        if row["field"] == "inference" and int(row["frame_id"]) != 0:
            samples[row["contention_label"]].append(round(float(row["duration_ms"]) * 1000))
    assert all(len(values) == 7196 for values in samples.values())
    return {level: sum(values) / len(values) / 1e6 for level, values in samples.items()}


def load_audit(grid, design, arms, services):
    max_error = 0.
    for cell, d in design.items():
        if d["panel"] == "xr_dl":
            continue
        radio, gpu = float(d["radio_target"]), float(d["gpu_target"])
        bg = max(0., float(d["bg_required_fraction"]))
        jobs = max(0., float(d["gpu_required_job_s"]))
        radio_floor, gpu_floor = float(d["radio_floor"]), float(d["gpu_floor"])
        expected_floor = int(d["fps"]) * services[d["stress"]]
        assert math.isclose(gpu_floor, expected_floor, abs_tol=1e-12)
        assert math.isclose(float(d["bg"]), bg, abs_tol=1e-13)
        assert math.isclose(float(d["gpu_bg"]), jobs, abs_tol=1e-13)
        mapping = radio_floor + bg / .9, gpu_floor * (1 + jobs / int(d["fps"]))
        is_feasible = max(abs(mapping[0] - radio), abs(mapping[1] - gpu)) <= .01 + 1e-12 and jobs <= 60
        assert is_feasible == (d["feasible"] == "1")
        if not is_feasible:
            assert d["reason"] == "gpu_below_floor"
            assert gpu_floor - gpu > .01 and not grid[cell]["n_sessions"]
            continue
        high = arms[cell, "near_high"]
        p = max(1 / int(d["n_ue"]), 1 - bg)
        for direction in ("ul", "dl"):
            capacity = float(high[f"rate_{direction}"]) / (.9 * p)
            rho = (int(d["fps"]) * int(high[f"{direction}_B"]) + float(d[f"bg_{direction}_B_s"])) / (.9 * capacity)
            assert math.isclose(rho, float(high[f"rho_{direction}"]), abs_tol=1e-12)
        saved = float(high["rho_radio"]), float(high["rho_gpu"])
        for actual, calculated in zip(saved, mapping, strict=True):
            assert math.isclose(actual, calculated, abs_tol=1e-12)
        errors = abs(radio - saved[0]), abs(gpu - saved[1])
        max_error = max(max_error, *errors)
        assert max(errors) <= .01 and float(grid[cell]["near_high_rho_ul"]) == float(high["rho_ul"])
    return max_error


def check_pilot_reuse(root, primaries, grid):
    pilots = sorted((root / "raw/pilot").glob("*.npz"))
    assert len(pilots) == 5
    for pilot in pilots:
        deadline = 1000 * float(grid[pilot.stem]["deadline_ms"])
        with np.load(pilot) as old, np.load(primaries[pilot.stem]) as new:
            n = len(old["seeds"])
            assert n == 20
            np.testing.assert_array_equal(old["seeds"], new["seeds"][:n])
            for j in range(4):
                for k, f in enumerate(np.split(old[f"frames{j}"], old[f"ends{j}"][:-1])):
                    status, latency = f[:, :2].T
                    counts = [len(f), ((status == 1) & (latency <= deadline)).sum(),
                              (status == 1).sum(), (status == 2).sum(),
                              (status == 3).sum(), (status == 0).sum()]
                    np.testing.assert_array_equal(new["session"][k, j, :6], counts)
    print("PASS 5 pilot checkpoints: 20 original seeds and frame counts reused per cell.")


def decision(grid_row, cell_arms, which):
    means = [float(a["m_mean"]) for a in cell_arms]
    met = [int(a["met"]) for a in cell_arms]
    near = int(grid_row["offered_high"])
    if which == "site":
        pair = (near, near + 2)
        choice = min(pair, key=means.__getitem__)
    else:
        pair = (1, 0)
        choice = int(means[1] <= float(grid_row["deadline_ms"]))
    reference = max(pair, key=met.__getitem__)
    alt = next(a for a in pair if a != choice)
    regret = (met[reference] - met[choice]) / (int(grid_row["n_sessions"]) * WINDOW)
    assert grid_row[f"{which}_m"] == ARMS[choice] and grid_row[f"{which}_r"] == ARMS[reference]
    assert math.isclose(regret, float(grid_row[f"{which}_regret_fps"]), abs_tol=1e-12)
    return regret, alt, choice


def paired_ci(checkpoint, alt, choice):
    with np.load(checkpoint) as saved:
        assert tuple(saved["arms"]) == ARMS
        met = saved["session"][:, :, list(saved["fields"]).index("met")]
    n = len(met)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([917023, n])))
    draws = rng.multinomial(n, [1 / n] * n, size=600)
    diff = met[:, alt] - met[:, choice]
    return np.maximum(0, np.quantile(draws @ diff / (n * WINDOW), [0.025, 0.975])).tolist()


def xr_counts(grid, arms, primaries):
    results = {}
    for cell in ("X0026", "X0003"):
        with np.load(primaries[cell]) as data:
            assert tuple(data["arms"]) == ARMS
            counts = data["session"].sum(axis=0)
            fields = data["fields"].tolist()
        for arm, values in zip(ARMS, counts, strict=True):
            c = {k: int(v) for k, v in zip(fields, values, strict=True)}
            published = arms[cell, arm]
            assert all(int(published[k]) == c[k] for k in fields)
            assert c["released"] == c["offered"] + c["not_at_gnb"]
            assert c["not_at_gnb"] >= c["lost_ul"]
            assert c["offered"] == c["complete"] + c["lost_dl"] + c["censored"]
            assert c["complete"] >= c["met"] and c["censored"] >= c["unresolved"]
            assert float(published["pdb_ms"]) == 10
            assert float(published["r_miss_lower_bound"]) == (
                c["offered"] - c["met"] - c["unresolved"]) / c["offered"]
            assert float(published["r_miss_upper_bound"]) == (c["offered"] - c["met"]) / c["offered"]
            if arm == "near_high":
                assert int(grid[cell]["offered"]) == c["offered"] and int(grid[cell]["met"]) == c["met"]
            results[f"{cell}/{arm}"] = c | {"ul_not_arrived_without_loss": c["not_at_gnb"] - c["lost_ul"]}
    return results


def main():
    root = Path(sys.argv[1])
    grid = unique(read(root / "results/grid_cov.csv"), lambda x: x["id"])
    design = unique(read(root / "results/design_cov.csv"), lambda x: x["id"])
    arms = unique(read(root / "results/arms_cov.csv"), lambda x: (x["id"], x["arm"]))
    primaries, manifest = inventory(root, grid, design)
    assert set(arms) == {(i, a) for i in primaries for a in ARMS}
    cross_check(root, primaries, manifest)
    check_pilot_reuse(root, primaries, grid)
    services = service_means(root / "inputs/smec_samples.csv")
    result = {"max_load_error": load_audit(grid, design, arms, services),
              "gpu_service_seconds": services, "grid_counts": {}, "witnesses": {}}
    for group in sorted({(g["app"], g["panel"]) for g in grid.values()}):
        result["grid_counts"]["/".join(group)] = dict(Counter(
            g["status"] for g in grid.values() if (g["app"], g["panel"]) == group
        ))
    decision_values = {}
    for i in primaries:
        row = grid[i]
        if row["app"] == "XR":
            continue
        a = [arms[i, name] for name in ARMS]
        for field in ("offered", "met"):
            assert row[field] == a[1][field]
        measured = 1 - int(row["met"]) / int(row["offered"])
        assert math.isclose(measured, float(row["r_miss"]), abs_tol=1e-14)
        assert int(float(row["m_miss"])) == (float(row["m_mean"]) > float(row["deadline_ms"]))
        decision_values[i] = {k: decision(row, a, k) for k in ("quality", "site")}
    for cell in ("A030060", "AR090", "AR110", "AR094", "AU110", "A110060", "A120060",
                 "A060070", "A060080", "A030080", "GU108"):
        g = grid[cell]
        a = arms[cell, "near_high"]
        n = int(g["n_sessions"])
        scores = {}
        for name, (regret, alternate, choice) in decision_values[cell].items():
            ci = paired_ci(primaries[cell], alternate, choice)
            np.testing.assert_allclose(ci, [float(g[f"{name}_regret_lo"]), float(g[f"{name}_regret_hi"])])
            scores[name] = {"regret": regret, "ci": ci}
        load = {arm: [float(g[f"{arm}_rho_ul"]), float(g[f"{arm}_rho_gpu"])] for arm in ARMS}
        result["witnesses"][cell] = {
            "n": n, "load_ul_gpu": load,
            "misses": int(g["offered"]) - int(g["met"]), "offered": int(g["offered"]),
            "miss_pred": float(g["m_miss"]), "miss_share": 1 - int(g["met"]) / int(g["offered"]),
            "ul_loss": int(a["lost_ul"]), "dl_loss": int(a["lost_dl"]),
            "model_ms": g["m_mean"], "met_fps": {arm: int(arms[cell, arm]["met"]) / (n * WINDOW)
                                               for arm in ARMS}, **scores,
        }
    result["quality_max"], result["site_max"] = (max(decision_values, key=lambda i: decision_values[i][k][0])
                                                 for k in ("quality", "site"))
    result["gaming_null"] = [sum(all(k[0] == 0 for k in v.values()) for i, v in decision_values.items()
                                 if i.startswith("G")), sum(i.startswith("G") for i in decision_values)]
    result["ar_line_min_wrong"] = min(float(g["radio_target"]) for g in grid.values()
                                      if g["id"].startswith("AR") and float(g["quality_regret_lo"]) > 0)
    result["xr"] = xr_counts(grid, arms, primaries)
    destination = Path(__file__).parent / "rescore.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(f"PASS {len(grid)} unique IDs, {len(primaries)} feasible primaries, {len(arms)} unique arm rows")
    print(f"PASS max nominal load deviation {result['max_load_error']:.12g}, 8 XR denominators")
    print(f"Maxima {result['quality_max']}/{result['site_max']}, gaming null {result['gaming_null']}")


if __name__ == "__main__":
    main()

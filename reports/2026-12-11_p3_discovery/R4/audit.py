"""Independent R4 rescore from arm counts and raw session checkpoints."""
import csv
import json
import math
import tarfile
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from functools import cache
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
D3B = Path.home() / "papers/r2/p3disc/D3b"
D3 = D3B.parent / "D3"
RESULT = D3B / "results"
WINDOWS = ((4, 16), (4, 64), (16, 64))
METRICS = ("error_pp", "site_regret_share_pp", "quality_regret_share_pp")
CLASSES = ("flip", "vanish", "emerge", "grow", "shrink", "stable", "unresolved")
ARMS = ("near_low", "near_high", "far_low", "far_high")
SERVERS = ("gcp", "colab", "kaggle1", "kaggle2", "kaggle3", "kaggle4")
CASES = {"S0331", "S0798", "S0087", "S0599", "S0959", "S0272", "S0343"}
BANDS = ("[0,0.9)", "[0.9,1]", "(1,+inf)")
ICT = timezone(timedelta(hours=7))


def read_csv(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def write_csv(path, rows):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def stamp(seconds):
    return datetime.fromtimestamp(float(seconds), ICT).isoformat(timespec="milliseconds")


def job_key(row):
    return row["kind"], int(row["release_seconds"]), row["id"]


def load_record(path):
    with np.load(path, allow_pickle=False) as data:
        assert tuple(data["arms"]) == ARMS
        return json.loads(data["record"].item()), data["session"], list(data["fields"])


def release_manifest():
    assignment = read_csv(D3B / "inputs/assignment.csv")
    design = {r["id"] for r in read_csv(D3B / "inputs/design_d3.csv")}
    expected_sweep = {("sweep", length, rid) for length in (16, 64) for rid in design}
    assert len(design) == 1105
    sweep, checks, manifest, firsts = {}, Counter(), {}, {}
    for server in SERVERS:
        original = {job_key(r): r["n_sessions"] for r in assignment if r["server"] == server}
        out = D3B / "shards" / server / "out"
        saved = read_csv(out / "timings.csv")
        actual = {job_key(r): r["n_sessions"] for r in saved}
        assert len(saved) == len(actual) and original == actual
        assert (out / "regimes.txt").read_bytes() == (out.parent / "regimes.txt").read_bytes()
        log = (out / "execution.log").read_text()
        assert "PIPELINE_EXIT rc=0" in log
        assert f"START count={len(actual)} pending={len(actual)} " in log
        assert log.count("\nCHECKPOINT ") == len(actual)
        observed = {(p.parent.parent.name, int(p.parent.name), p.stem)
                    for p in out.rglob("*.npz")}
        assert observed == actual.keys() and not list(out.rglob("*.part"))
        for kind, length, rid in observed:
            path = out / kind / str(length) / (rid + ".npz")
            if kind == "sweep":
                key = kind, length, rid
                assert key not in sweep
                sweep[key] = path
            else:
                checks[length, rid] += 1
        for kind in ("sweep", "cross"):
            first = min((r for r in saved if r["kind"] == kind), key=lambda r: float(r["end_epoch"]))
            firsts[server, kind] = (stamp(first["end_epoch"]), first["id"], int(first["release_seconds"]))
        print(server, "unique checkpoints", len(actual), "first sweep/cross", firsts[server, "sweep"],
              firsts[server, "cross"])
    assert sweep.keys() == expected_sweep and checks == {(64, r): 6 for r in ("S0087", "S0331", "S0798")}
    for row in read_csv(RESULT / "regime_manifest.csv"):
        key = ("sweep", int(row["release_seconds"]), row["id"])
        assert key not in manifest and sweep[key] == Path(row["path"])
        assert row["server"] == row["assigned_server"] == sweep[key].parents[3].name
        manifest[key] = row
    assert manifest.keys() == sweep.keys()
    pilot = min(read_csv(D3B / "shards/pilot/out_v3/timings.csv"), key=lambda r: float(r["end_epoch"]))
    print("pilot first timing", stamp(pilot["end_epoch"]), pilot["id"])
    print("first sweep outcome", min(firsts[s, "sweep"] for s in SERVERS))
    print("first cross outcome", min(firsts[s, "cross"] for s in SERVERS))
    return {(length, rid): path for (_, length, rid), path in sweep.items()}


def kaggle_recovery():
    shards = D3B / "shards"
    delivery = shards / "kaggle_delivery"
    for index in range(1, 5):
        server = f"kaggle{index}"
        name = f"p3-d3b-long-cpu-{server}.log"
        missing_mount = (delivery / "fetched_diagnostics_v1" / server / name).read_text()
        assert "StopIteration" in missing_mount and "CHECKPOINT" not in missing_mount
        if index == 1:
            missing_timer = (delivery / "fetched_diagnostics_v2" / server / name).read_text()
            assert "/usr/bin/time: No such file or directory" in missing_timer
            assert "CHECKPOINT" not in missing_timer
        version = 3 if index == 1 else 2
        location = "fetched_versioned" if index == 1 else "fetched"
        version_log = (D3B / "logs/kaggle" / f"{server}_push_v3.1.log").read_text()
        assert f"Kernel version {version} successfully pushed" in version_log
        archive_path = delivery / location / server / f"{server}-out.tar.gz"
        with tarfile.open(archive_path) as archive:
            checkpoints = [m for m in archive.getmembers() if m.name.endswith(".npz")]
            keys = [Path(*Path(m.name).parts[-3:]) for m in checkpoints]
            assert len(keys) == len(set(keys)) == 60
            for member, key in zip(checkpoints, keys, strict=True):
                assert archive.extractfile(member).read() == (shards / server / "out" / key).read_bytes()
        print(server, "kernel version", version, "original archive checkpoints match", len(keys))


def different(first, second, key=""):
    if isinstance(first, dict):
        assert isinstance(second, dict) and first.keys() == second.keys()
        for field in first:
            yield from different(first[field], second[field], f"{key}.{field}")
    elif isinstance(first, list):
        for index, pair in enumerate(zip(first, second, strict=True)):
            yield from different(*pair, f"{key}[{index}]")
    elif first == second:
        return
    elif isinstance(first, (int, float)) and isinstance(second, (int, float)):
        if not (math.isnan(first) and math.isnan(second)):
            yield key, abs(first - second)
    else:
        yield key, math.inf


def cross_server():
    outcomes = []
    table = read_csv(RESULT / "cross_server.csv")
    for row in table:
        rid, server = row["id"], row["server"]
        ref = D3B / f"shards/gcp/out/cross/64/{rid}.npz"
        other = D3B / f"shards/{server}/out/cross/64/{rid}.npz"
        src, a, a_fields = load_record(ref)
        dst, b, b_fields = load_record(other)
        np.testing.assert_array_equal(a, b)
        assert a_fields == b_fields
        same_bytes = ref.read_bytes() == other.read_bytes()
        drift = dict(different(src, dst))
        peak = max(drift.values(), default=0.0)
        assert all(k.endswith(".completed_mean") for k in drift) and peak <= 1.82e-12
        assert same_bytes == (server == "colab")
        if server == "colab":
            copy = D3B / "shards/gcp_smoke_copy" / ref.name
            assert copy.read_bytes() == ref.read_bytes()
        assert int(row["file_byte_identical"]) == same_bytes
        assert row["sessions_identical"] == "1" and float(row["max_session_abs_diff"]) == 0
        assert int(row["differing_summary_fields"]) == len(drift)
        assert math.isclose(float(row["max_summary_abs_diff"]), peak, rel_tol=1e-15)
        for left, right in zip(src["arms"], dst["arms"], strict=True):
            assert left["lat_sum_us"] == right["lat_sum_us"] and left["complete"] == right["complete"]
        outcomes.append(dict(server=server, id=rid, bytes_equal=int(same_bytes),
                             session_arrays_equal=1, max_difference_ms=peak, fields=" ".join(drift)))
    assert {(r["server"], r["id"]) for r in outcomes} == {
        (server, rid) for server in SERVERS[1:] for rid in ("S0087", "S0331", "S0798")}
    assert len(outcomes) == 15
    write_csv(HERE / "cross_rescore.csv", outcomes)
    print("cross: byte equal", sum(r["bytes_equal"] for r in outcomes), "of", len(outcomes),
          "max difference ms", max(r["max_difference_ms"] for r in outcomes))


def bootstrap(n, entropy):
    return np.random.default_rng(entropy).multinomial(n, np.full(n, 1 / n), size=600).astype(float)


@cache
def within_window_weights(n):
    return bootstrap(n, (917023, n))


def pct95(x):
    return np.quantile(x, (.025, .975), axis=0)


def guarded_miss(offered, met, weights):
    failures = offered - met
    p = failures.sum(axis=0) / offered.sum(axis=0)
    raw_boot = (weights @ failures) / (weights @ offered)
    n = len(offered)
    var = ((failures - p * offered).std(axis=0, ddof=1) / offered.mean(axis=0)) ** 2 / n
    trials = np.divide(p * (1 - p), var, out=offered.sum(axis=0).astype(float), where=var > 0)
    trials = np.where((p == 0) | (p == 1), n, np.clip(trials, n, offered.sum(axis=0)))
    z2 = 1.959964 ** 2
    denominator = trials + z2
    center = (trials * p + z2 / 2) / denominator
    radius = np.sqrt(z2 * (trials * p * (1 - p) + z2 / 4)) / denominator
    lo, hi = pct95(raw_boot)
    return p, np.maximum(0, np.minimum(lo, center - radius)), np.minimum(1, np.maximum(hi, center + radius))


def scorer():
    by_key = defaultdict(dict)
    for length, path in ((4, D3 / "results/arms.csv"), (None, RESULT / "arms_long.csv")):
        for row in read_csv(path):
            seconds = length or int(row["release_seconds"])
            assert row["arm"] not in by_key[seconds, row["id"]]
            by_key[seconds, row["id"]][row["arm"]] = row
    return by_key


def score(path, length, rid, arms):
    record, array, fields = load_record(path)
    offered, met = (array[:, :, fields.index(name)] for name in ("offered", "met"))
    assert set(arms) == set(ARMS) and record["id"] == rid
    n = len(array)
    assert all(int(row["n_sessions"]) == n for row in arms.values())
    np.testing.assert_array_equal(offered.sum(axis=0), [int(arms[a]["offered"]) for a in ARMS])
    np.testing.assert_array_equal(met.sum(axis=0), [int(arms[a]["met"]) for a in ARMS])
    intervals = within_window_weights(n)
    p, lo, hi = guarded_miss(offered, met, intervals)
    for values, col in ((p, "r_miss"), (lo, "r_miss_lo"), (hi, "r_miss_hi")):
        np.testing.assert_allclose(values, [float(arms[a][col]) for a in ARMS], atol=1e-14, rtol=0)
    near = int(record["offered_high"])
    row = arms[ARMS[near]]
    fps, gate = int(row["fps"]), float(row["m_miss"])
    scaling = 100. / fps
    entropy = (917023, int(rid[1:]), int(rid.startswith("G")), 8)
    weights = bootstrap(n, entropy if length == 4 else (*entropy, length))
    nominal = 100 * (gate - (1 - int(row["met"]) / int(row["offered"])))
    error_bounds = (100 * gate - 100 * hi[near], 100 * gate - 100 * lo[near])
    miss_draw = 100 * (gate - weights @ (offered[:, near] - met[:, near]) / (weights @ offered[:, near]))
    metrics = {METRICS[0]: (nominal, error_bounds, miss_draw, nominal, error_bounds)}
    case = {}
    for name, (a, b) in (("site", (near, near + 2)), ("quality", (0, 1))):
        a_arm, b_arm = ARMS[a], ARMS[b]
        if name == "site":
            choice = a if float(arms[a_arm]["m_mean"]) <= float(arms[b_arm]["m_mean"]) else b
        else:
            choice = b if float(arms[b_arm]["m_mean"]) <= int(row["deadline_ms"]) else a
        assert ARMS[choice] == row[f"{name}_m"]
        other = b if choice == a else a
        diff_counts = int(arms[ARMS[choice]]["met"]) - int(arms[ARMS[other]]["met"])
        signed_fps = diff_counts / (length * n)
        paired = (met[:, choice] - met[:, other]) / length
        signed_bounds = pct95(intervals @ paired / n) * scaling
        point = max(0, -signed_fps) * scaling
        draw = scaling * np.maximum(0, weights @ (-paired) / n)
        regret_ci = tuple(np.maximum(0, -signed_bounds[::-1]))
        np.testing.assert_allclose(point / scaling, float(row[f"{name}_regret_fps"]), rtol=0, atol=1e-13)
        metrics[f"{name}_regret_share_pp"] = (point, regret_ci, draw, signed_fps * scaling,
                                               tuple(signed_bounds))
        if rid in CASES:
            case.update({f"{name}_regret_fps": point / scaling,
                         f"{name}_regret_lo": regret_ci[0] / scaling,
                         f"{name}_regret_hi": regret_ci[1] / scaling,
                         f"{name}_margin_pp": signed_fps * scaling,
                         f"{name}_margin_lo": signed_bounds[0], f"{name}_margin_hi": signed_bounds[1]})
    if rid in CASES:
        for j, arm in enumerate(ARMS):
            case.update({f"{arm}_miss_pct": 100 * p[j], f"{arm}_miss_lo": 100 * lo[j],
                         f"{arm}_miss_hi": 100 * hi[j], f"{arm}_met": int(met[:, j].sum()),
                         f"{arm}_offered": int(offered[:, j].sum())})
    return dict(metrics=metrics, precision=np.maximum(p - lo, hi - p) < .01, case=case,
                row=row, p=p[near], pguard=(lo[near], hi[near]))


def band(value):
    return BANDS[0 if value < .9 else 1 if value <= 1 else 2]


def amplitude(bounds):
    lo, hi = bounds
    return (0 if lo <= 0 <= hi else min(abs(lo), abs(hi))), max(abs(lo), abs(hi))


def classification(a, b, delta, sa, sb):
    amin, amax = a
    bmin, bmax = b
    dmin, dmax = delta
    rules = (
        sa[0] > 1 and sb[1] < -1 or sb[0] > 1 and sa[1] < -1,
        amin > 1 >= bmax,
        bmin > 1 >= amax,
        dmin > 1 and (amin > 1 or bmax <= 1),
        dmax < -1 and (bmin > 1 or amax <= 1),
        -1 <= dmin and dmax <= 1,
        True,
    )
    return next(label for label, applies in zip(CLASSES, rules, strict=True) if applies)


def change(old, new, metric):
    x, xci, xboot, sx, sxi = old
    y, yci, yboot, sy, syi = new
    xx, yy = amplitude(xci), amplitude(yci)
    boot_abs = np.abs(yboot) - np.abs(xboot)
    dl, du = pct95(boot_abs)
    raw_delta = (dl, du)
    signed_delta = list(pct95(yboot - xboot))
    if metric == "error_pp":
        dl, du = min(dl, yy[0] - xx[1]), max(du, yy[1] - xx[0])
        signed_delta = (min(signed_delta[0], yci[0] - xci[1]), max(signed_delta[1], yci[1] - xci[0]))
    change_point = abs(y) - abs(x)
    p = classification((abs(x),) * 2, (abs(y),) * 2, (change_point,) * 2,
                       (sx,) * 2, (sy,) * 2)
    ci = classification(xx, yy, (dl, du), sxi, syi)
    # Equivalence requires the entire CI within the tolerance, including
    # strict endpoints. A flip can be meaningful with zero magnitude change.
    practical_change = ci in CLASSES[:5] or dl > 1 or du < -1
    equivalence = -1 < dl <= du < 1 and ci == "stable"
    tier = "changed" if practical_change else "unchanged" if equivalence else "unresolved"
    return p, ci, tier, (dl, du), raw_delta, signed_delta


def r_squared(scored, length):
    data = [v for (l, rid), v in sorted(scored.items()) if l == length and rid.startswith("S")]
    assert len(data) == 1024
    bins_r = (.25, .5, .75, 1., 1.25, 1.5, 2.)
    bins_g = (.5, .75, 1., 1.25, 1.5, 2., 3.)
    values = np.asarray([v["metrics"]["error_pp"][0] for v in data])
    keys = list(zip(np.digitize([float(v["row"]["rho_radio"]) for v in data], bins_r),
                    np.digitize([float(v["row"]["rho_gpu"]) for v in data], bins_g), strict=True))
    assignment = np.random.default_rng(73401).permutation(1024) % 4
    prediction = np.empty(1024)
    empty = 0
    for held in range(4):
        trained = defaultdict(list)
        for j in np.flatnonzero(assignment != held):
            trained[keys[j]].append(values[j])
        default = values[assignment != held].mean()
        for j in np.flatnonzero(assignment == held):
            samples = trained.get(keys[j])
            prediction[j] = np.mean(samples) if samples else default
            empty += samples is None
    return float(1 - np.mean((values - prediction) ** 2) / np.var(values)), empty


def main():
    manifest = release_manifest()
    kaggle_recovery()
    cross_server()
    arm_blocks = scorer()
    expected = {rid for _, rid in manifest}
    assert arm_blocks.keys() == {(l, rid) for l in (4, 16, 64) for rid in expected}
    print("unique arms 4/16/64:", *(sum(len(v) for (l, _), v in arm_blocks.items() if l == length)
                                  for length in (4, 16, 64)))
    scored = {}
    case_rows = []
    for (length, rid), arms in sorted(arm_blocks.items()):
        path = manifest[length, rid] if length != 4 else D3 / "raw/sweep" / f"{rid}.npz"
        rec = score(path, length, rid, arms)
        scored[length, rid] = rec
        assert rec["precision"].all() == bool(int(rec["row"]["precision_all"]))
        if length != 4:
            n4 = int(arm_blocks[4, rid]["near_low"]["n_sessions"])
            assert int(rec["row"]["n_sessions"]) == max(20, math.ceil(4 * n4 / length))
        if rec["case"]:
            case_rows.append(dict(length=length, id=rid, **rec["case"]))
    write_csv(HERE / "case_rescore.csv", case_rows)
    for length in (4, 16, 64):
        rows = [r for (l, _), r in scored.items() if l == length]
        miss = [r["p"] for r in rows]
        error = [r["metrics"]["error_pp"][0] for r in rows]
        print("length", length, "miss near offered %", 100 * np.mean(miss), "MAE pp", np.mean(np.abs(error)),
              "R2 and empty bins", r_squared(scored, length), "precision regimes and arms",
              sum(r["precision"].all() for r in rows), sum(r["precision"].sum() for r in rows))

    original_rows = read_csv(RESULT / "changes.csv")
    original = {(int(r["from_seconds"]), int(r["to_seconds"]), r["metric"], r["id"]): r
                for r in original_rows}
    assert len(original) == len(original_rows) == 9945
    labels, narrow = defaultdict(Counter), defaultdict(Counter)
    details = []
    class_disagreements = []
    for (a, b, name, rid), row in sorted(original.items()):
        left, right = scored[a, rid], scored[b, rid]
        one, two = left["metrics"][name], right["metrics"][name]
        point, ci, tier, (lo, hi), boot, delta_ci = change(one, two, name)
        if (point, ci) != (row["point_class"], row["ci_class"]):
            class_disagreements.append((a, b, name, rid, point, ci, row["point_class"], row["ci_class"]))
        np.testing.assert_allclose([lo, hi], [float(row["delta_magnitude_" + key]) for key in ("lo", "hi")],
                                   rtol=0, atol=5e-12)
        np.testing.assert_allclose(delta_ci, [float(row["delta_" + key]) for key in ("lo", "hi")],
                                   rtol=0, atol=5e-12)
        panel = left["row"]["panel"]
        radio, gpu = (band(float(left["row"][f"rho_{axis}"])) for axis in ("radio", "gpu"))
        for p in ("all", panel):
            for x in ("all", radio):
                for y in ("all", gpu):
                    labels[a, b, name, p, x, y, "point_class"][point] += 1
                    labels[a, b, name, p, x, y, "ci_class"][ci] += 1
        all_arms_precise = left["precision"].all() and right["precision"].all()
        cell = narrow[a, b, name]
        cell[tier] += 1
        cell["point_stable_ci_unresolved"] += point == "stable" and ci == "unresolved"
        cell["point_stable_ci_unresolved_crosses_equivalence"] += (
            point == "stable" and ci == "unresolved" and (lo < -1 or hi > 1))
        cell["ci_stable_with_imprecise_arm"] += ci == "stable" and not all_arms_precise
        cell["ci_stable_with_degenerate_delta"] += ci == "stable" and lo == hi
        details.append(dict(start=a, finish=b, metric=name, id=rid, point=point, ci=ci, tier=tier,
                            delta=two[0] - one[0], delta_lo=delta_ci[0], delta_hi=delta_ci[1],
                            magnitude_lo=lo, magnitude_hi=hi, bootstrap_lo=boot[0], bootstrap_hi=boot[1],
                            all_arms_precise=int(all_arms_precise)))
    mismatches = []
    for row in read_csv(RESULT / "change_counts.csv"):
        key = (int(row["from_seconds"]), int(row["to_seconds"]), row["metric"],
               row["panel"], row["radio_band"], row["gpu_band"], row["classification"])
        computed = labels[key]
        expected_counts = tuple(int(row[c]) for c in CLASSES)
        if expected_counts != tuple(computed[c] for c in CLASSES):
            mismatches.append((key, expected_counts, tuple(computed[c] for c in CLASSES)))
        assert sum(computed.values()) == int(row["regimes"])
    write_csv(HERE / "change_rescore.csv", details)
    precision = [dict(start=a, finish=b, metric=name, **values) for (a, b, name), values in narrow.items()]
    write_csv(HERE / "precision.csv", precision)
    print("classification disagreements", len(class_disagreements), class_disagreements[:20])
    print("change_counts disagreements", len(mismatches), mismatches[:10])
    for (a, b, name), values in narrow.items():
        key = (a, b, name, "all", "all", "all")
        print(key[:3], "point", [labels[*key, "point_class"][c] for c in CLASSES],
              "CI", [labels[*key, "ci_class"][c] for c in CLASSES], dict(values))
    for row in case_rows:
        if row["id"] in ("S0331", "S0798", "S0599", "S0959"):
            print(row["id"], row["length"], *(row[k] for k in ("site_regret_fps", "site_regret_lo",
                  "site_regret_hi", "quality_regret_fps", "quality_regret_lo", "quality_regret_hi",
                  "quality_margin_pp", "quality_margin_lo", "quality_margin_hi")))


if __name__ == "__main__":
    main()

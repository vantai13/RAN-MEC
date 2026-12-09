"""Service-block refinement, explored on old probes and frozen before new episodes."""

import concurrent.futures
import gzip
import json
import math
import random
import sys

from analyze import (BLOCKS, ROOT, block_observed, group, matched_profiles, materialize,
                     mean, parse, probes_by_group, q_upper, read_json, write_json)
from capture import LEVELS, run, sha


METHODS = ("add_mean", "add_localmin", "scaled_mean", "scaled_localmin",
           "scaled_mask2", "scaled_mask3", "scaled_mask4", "scaled_mask6", "stable_ratio")


def shapes(row, bank, w, method):
    variants = matched_profiles(row, bank)
    n = len(row["service"])
    output = []
    for u in range(0, n, w):
        vals = [sum(v[u:u + w]) for v in variants]
        lo, avg, hi = min(vals), mean(vals), max(vals)
        if method == "add_mean":
            center, scale = avg, 1
        elif method == "add_localmin":
            center, scale = lo, 1
        elif method == "scaled_mean":
            center, scale = avg, max(1, avg - lo)
        elif method == "scaled_localmin":
            center, scale = lo, max(1, math.sqrt(1 + avg))
        elif method.startswith("scaled_mask"):
            center, scale = (lo if lo >= int(method[-1]) else 0), max(1, hi - lo)
        else:
            center, scale = (lo if lo >= 3 and lo >= 0.55 * avg else 0), max(1, hi - lo)
        output.append((center, scale))
    return output


def margins(rows, bank, w, method):
    residuals = []
    for row in rows:
        parts = shapes(row, bank, w, method)
        observed = block_observed(row, w)
        residuals.append(max((x - y) / scale for (x, scale), y in zip(parts, observed)))
    return max(0, q_upper(residuals))


def measure(rows, bank, w, method, q):
    total = retained = misses = zero = 0
    for row in rows:
        parts = shapes(row, bank, w, method)
        observed = block_observed(row, w)
        lower = [max(0, math.floor(x - scale * q + 1e-9)) for x, scale in parts]
        total += sum(observed)
        retained += sum(lower)
        misses += any(x > y for x, y in zip(lower, observed))
        zero += sum(lower) == 0
    return {"probe_count": len(rows), "retained_packets": retained, "received_packets": total,
            "retained_share": retained / total,
            "episodes_violating_floor": misses, "observed_violation_rate": misses / len(rows),
            "zero_floor_episodes": zero, "q": q}


def discover():
    bank = probes_by_group(materialize("dev_probe"))
    cal, test = (materialize(x) for x in ("cal_probe", "test_probe"))
    measurements = {}
    for w in BLOCKS:
        measurements[str(w)] = {
            m: measure(test, bank, w, m, margins(cal, bank, w, m)) for m in METHODS
        }
    score = measurements["8"]
    usable = [m for m in METHODS if score[m]["observed_violation_rate"] <= .10]
    pool = [m for m in usable if m != "add_mean"] or usable or ["add_mean"]
    chosen = max(pool, key=lambda m: (score[m]["retained_share"], -score[m]["observed_violation_rate"]))
    write_json("v2_discovery_expanded.json", {"selected": chosen, "results": measurements})
    print(chosen, json.dumps(score, indent=2))


def capture(split, workers):
    for name, checksum in read_json("v2.lock.json").items():
        assert sha(ROOT / name) == checksum
    if split == "test":
        for name, checksum in read_json("v2_calibration_receipt.json").items():
            assert sha(ROOT / name) == checksum
    settings = {
        "cal": (120, 14057008, 502000),
        "test": (180, 14057009, 503000),
    }
    n, seed, start = settings[split]
    rng = random.Random(seed)
    items = [{"id": i, "scheduler": rng.choice(LEVELS[0]), "background": rng.choice(LEVELS[1]),
              "distance": rng.choice(LEVELS[2]), "rate": 1, "probe": True, "channel": "epa",
              "run": start + i} for i in range(n)]
    path = ROOT / f"v2_{split}.jsonl.gz"
    with path.open("xb") as bundle, gzip.GzipFile(fileobj=bundle, mode="wb", mtime=0) as stream:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            for i, entry in enumerate(pool.map(run, items), 1):
                stream.write((json.dumps(entry, separators=(",", ":")) + "\n").encode())
                if i % 30 == 0:
                    print(f"v2_{split}: {i}/{n}", flush=True)
    (ROOT / f"v2_{split}.sha256").write_text(f"{sha(path)}  {path.name}\n", encoding="ascii")


def calibrate():
    bank = probes_by_group(materialize("dev_probe"))
    rows = materialize("v2_cal")
    calibration = {
        str(w): {m: margins(rows, bank, w, m) for m in METHODS} for w in BLOCKS
    }
    write_json("v2_calibration.json", calibration)
    write_json("v2_calibration_receipt.json", {
        p: sha(ROOT / p) for p in ("v2_calibration.json", "v2_cal.sha256", "v2.lock.json")
    })


def evaluate():
    bank = probes_by_group(materialize("dev_probe"))
    cal = read_json("v2_calibration.json")
    test = materialize("v2_test")
    selection = read_json("v2_selection.json")["primary"]
    full = {
        str(w): {m: measure(test, bank, w, m, cal[str(w)][m]) for m in METHODS}
        for w in BLOCKS
    }
    tuned, control = (full["8"][m] for m in (selection, "add_mean"))
    gain = 100 * (tuned["retained_share"] - control["retained_share"])
    verdict = "SIGNAL" if gain >= 10 and tuned["observed_violation_rate"] <= .10 else "BELOW_SCREEN"
    write_json("v2_summary.json", {"selection": selection, "gain_pp_at_8ms": gain,
                                     "verdict": verdict, "results": full})
    print(verdict, selection, f"gain {gain:.2f} pp", json.dumps(full["8"], indent=2))


if __name__ == "__main__":
    op, *args = sys.argv[1:]
    if op == "capture":
        capture(args[0], int(args[1]))
    else:
        {"discover": discover, "calibrate": calibrate, "evaluate": evaluate}[op]()

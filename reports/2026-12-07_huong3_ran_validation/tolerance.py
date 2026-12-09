"""Calibrate a one-sided binomial tolerance margin before fresh probe evaluation."""

import concurrent.futures
import gzip
import json
import math
import random
import sys

from analyze import BLOCKS, ROOT, block_observed, materialize, probes_by_group, q_upper, read_json, write_json
from capture import LEVELS, run, sha
from service_v2 import measure, shapes


METHODS = ("add_mean", "scaled_mask2")


def tolerance_rank(n):
    # With nominal miscoverage .10, bound the chance that a selected margin
    # lies below the population 90th percentile by 1/40 for each method.
    denominator = 10 ** n
    tail = 0
    rank = n + 1
    for k in range(n, 0, -1):
        tail += math.comb(n, k) * 9 ** k
        if 40 * tail > denominator:
            break
        rank = k
    if rank > n:
        raise ValueError("Calibration sample too small for tolerance rank")
    return rank


def verify():
    for path, checksum in read_json("v3.lock.json").items():
        assert sha(ROOT / path) == checksum


def capture(split):
    verify()
    if split == "test":
        for path, checksum in read_json("v3_calibration_receipt.json").items():
            assert sha(ROOT / path) == checksum
    seed, first_run = {"cal": (14057010, 504000), "test": (14057011, 505000)}[split]
    rng = random.Random(seed)
    cases = [
        {"id": i, "scheduler": rng.choice(LEVELS[0]), "background": rng.choice(LEVELS[1]),
         "distance": rng.choice(LEVELS[2]), "rate": 1, "probe": True,
         "channel": "epa", "run": first_run + i}
        for i in range(240)
    ]
    path = ROOT / f"v3_{split}.jsonl.gz"
    with path.open("xb") as stream, gzip.GzipFile(fileobj=stream, mode="wb", mtime=0) as bundle:
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            for i, entry in enumerate(pool.map(run, cases), 1):
                bundle.write((json.dumps(entry, separators=(",", ":")) + "\n").encode())
                if i % 30 == 0:
                    print(f"v3_{split} {i}/{len(cases)}", flush=True)
    (ROOT / f"v3_{split}.sha256").write_text(f"{sha(path)}  {path.name}\n", encoding="ascii")


def calibrate():
    verify()
    cal = materialize("v3_cal")
    bank = probes_by_group(materialize("dev_probe"))
    rank = tolerance_rank(len(cal))
    cutoffs = {}
    for w in BLOCKS:
        cutoffs[str(w)] = {}
        for m in METHODS:
            deficits = [
                max((center - y) / scale for (center, scale), y in zip(shapes(r, bank, w, m), block_observed(r, w)))
                for r in cal
            ]
            cutoffs[str(w)][m] = {
                "tolerance": max(0, sorted(deficits)[rank - 1]), "marginal": max(0, q_upper(deficits))
            }
    write_json("v3_calibration.json", {"tolerance_rank": rank, "cutoffs": cutoffs})
    receipt = ("v3.lock.json", "v3_calibration.json", "v3_cal.sha256")
    write_json("v3_calibration_receipt.json", {path: sha(ROOT / path) for path in receipt})
    print(f"Tolerance rank {rank} of {len(cal)}")


def evaluate():
    verify()
    for path, checksum in read_json("v3_calibration_receipt.json").items():
        assert sha(ROOT / path) == checksum
    test = materialize("v3_test")
    bank = probes_by_group(materialize("dev_probe"))
    cal = read_json("v3_calibration.json")
    output = {}
    for w, methods in cal["cutoffs"].items():
        output[w] = {
            m: {key: measure(test, bank, int(w), m, q) for key, q in margins.items()}
            for m, margins in methods.items()
        }
    a, b = (output["8"][m]["tolerance"] for m in ("add_mean", "scaled_mask2"))
    gain = (b["retained_share"] - a["retained_share"]) * 100
    result = {"rank": cal["tolerance_rank"], "gain_pp": gain,
              "signal": gain >= 10 and b["observed_violation_rate"] <= .10, "results": output}
    write_json("v3_summary.json", result)
    print(json.dumps({"gain_pp": gain, "signal": result["signal"], "8_ms": output["8"]}, indent=2))


if __name__ == "__main__":
    command, *args = sys.argv[1:]
    if command == "capture":
        capture(args[0])
    elif command == "check":
        assert tolerance_rank(120) == 115
        assert 216 < tolerance_rank(240) <= 240
        print("PASS: exact binomial tolerance-index checks")
    else:
        {"calibrate": calibrate, "evaluate": evaluate}[command]()

"""Independently reproduce the main service-reserve results from recorded events."""

import gzip
import hashlib
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def source(split):
    raw = ROOT / f"{split}.jsonl.gz"
    assert checksum(raw) == (ROOT / f"{split}.sha256").read_text().split()[0]
    with gzip.open(raw, "rt", encoding="utf-8") as stream:
        for line in stream:
            run = json.loads(line)
            info = run["case"]
            key = (info["scheduler"], info["background"], info["distance"])
            blocks = Counter((t + 1 - 320_000_000) // 8_000_000
                             for kind, t, *_ in run["events"]
                             if kind == "rx" and 320_000_000 <= t + 1 < 380_000_000)
            yield key, [blocks[j] for j in range(8)]


def main():
    receipts = ("design.lock.json", "calibration_receipt.json", "v2.lock.json",
                "v2_calibration_receipt.json", "v3.lock.json", "v3_calibration_receipt.json")
    for item in receipts:
        for path, value in read(item).items():
            assert checksum(ROOT / path) == value
    bank = defaultdict(list)
    for group, payload in source("dev_probe"):
        bank[group].append(payload)

    def parameters(group, method):
        for vals in zip(*bank[group], strict=True):
            if method == "add_mean":
                yield Fraction(sum(vals), len(vals)), 1
            else:
                yield min(vals) if min(vals) >= 2 else 0, max(1, max(vals) - min(vals))

    def check(cal_data, test_data, rank, method, expected, summary):
        residuals = [
            max(Fraction(a - got, b) for (a, b), got in zip(parameters(group, method), obs, strict=True))
            for group, obs in source(cal_data)
        ]
        margin = max(0, sorted(residuals)[rank - 1])
        assert abs(float(margin) - expected) <= 1e-9
        buckets = defaultdict(lambda: [0, 0, 0, 0])
        for group, obs in source(test_data):
            reserve = [max(0, math.floor(a - b * margin)) for a, b in parameters(group, method)]
            count = buckets[group]
            count[0] += 1
            count[1] += sum(obs)
            count[2] += sum(reserve)
            count[3] += any(a > b for a, b in zip(reserve, obs, strict=True))
        n, recv, kept, misses = (sum(v[i] for v in buckets.values()) for i in range(4))
        assert (n, recv, kept, misses) == tuple(summary[k] for k in ("probe_count", "received_packets",
                                                                   "retained_packets", "episodes_violating_floor"))
        return {"n": n, "received": recv, "retained": kept, "violations": misses, "margin": float(margin),
                "by_group": {"/".join(map(str, g)): counts for g, counts in sorted(buckets.items())}}

    data = {}
    n = 240
    alpha = Fraction(1, 40)
    threshold = next(k for k in range(217, n + 1) if sum(
        Fraction(math.comb(n, i) * 9 ** i, 10 ** n) for i in range(k, n + 1)) <= alpha)
    v3 = read("v3_summary.json")
    assert v3["rank"] == threshold
    for method in ("add_mean", "scaled_mask2"):
        v2 = read("v2_summary.json")["results"]["8"][method]
        data["v2/" + method] = check("v2_cal", "v2_test", 109, method, v2["q"], v2)
        for rule, rank in (("marginal", 217), ("tolerance", threshold)):
            row = v3["results"]["8"][method][rule]
            data["v3/" + rule + "/" + method] = check("v3_cal", "v3_test", rank, method, row["q"], row)
    with (ROOT / "audit_service.json").open("x", encoding="utf-8") as out:
        json.dump(data, out, indent=2)
        out.write("\n")
    print(f"OK: {len(receipts)} receipts, six 8 ms method/panel checks, exact tolerance rank {threshold}")


if __name__ == "__main__":
    main()

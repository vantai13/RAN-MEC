"""Recompute LTE episode labels and calibrated decisions without importing the scorer."""

import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def sha(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def records(name):
    path = ROOT / f"{name}.jsonl.gz"
    assert sha(path) == (ROOT / f"{name}.sha256").read_text().split()[0]
    with gzip.open(path, "rt") as file:
        return [json.loads(line) for line in file]


def main():
    cal = json.loads((ROOT / "calibration.json").read_text())
    selection = json.loads((ROOT / "discovery.json").read_text())
    result = {}
    for split in ("test", "stress"):
        with (ROOT / f"{split}_decisions.csv").open(newline="") as file:
            decisions = list(csv.DictReader(file))
        raw = records(split)
        pair = Counter()
        checked = Counter()
        direct = Counter()
        for row, entry in zip(decisions, raw, strict=True):
            seq_times = {seq: t for typ, t, seq, site, _, _ in entry["events"]
                         if typ == "tx" and 320_000_000 <= t < 368_000_000}
            receptions = {seq: t for typ, t, seq, site, _, _ in entry["events"] if typ == "rx"}
            missed = 0
            for seq, begin in seq_times.items():
                stop = receptions.get(seq, 10**30)
                missed += stop - begin > 20_000_000
            safe = int(missed * 20 <= len(seq_times))
            assert int(row["id"]) == entry["case"]["id"]
            assert [int(row[c]) for c in ("safe", "late", "offered")] == [safe, missed, len(seq_times)]
            flags = {}
            for method, values in cal["unsafe_scores"].items():
                s = float(row[f"{method}_score"])
                bad_rank = sum(v <= s for v in values) + 1
                good = int(bad_rank * 10 <= (1 + len(values)))
                assert good == int(row[f"{method}_approve"])
                flags[method] = good
                checked["approvals"] += 1
                if s <= .05:
                    direct[f"{method}/{'safe' if safe else 'unsafe'}"] += 1
            if safe:
                key = f"{flags[selection['phase']]}{flags[selection['baseline']]}"
                pair[key] += 1
            checked["labels"] += 1
            checked[f"eligible/{safe}"] += len(seq_times)
        result[split] = {
            "checks": dict(checked), "paired_safe_phase_then_flat": dict(pair),
            "unadjusted_score_cut_0.05_diagnostic": dict(direct),
        }
    with (ROOT / "audit.json").open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2)
        out.write("\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

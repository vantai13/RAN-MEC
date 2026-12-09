"""Check training CRNs and baseline outcomes shared by the new replay and pilot v5b."""

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path


TRAIN = frozenset(range(18000, 18010))
ARMS = frozenset(("L0", "L1", "L2", "L3", "L4", "L5", "L1-ew", "REF"))
FIELDS = ("offered", "met", "rival_offered", "rival_met", "inter_edge_mb", "wrong_mb",
          "blocking_ms", "early_freeze_ms", "service_freeze_ms",
          "state_mb", "replay_input_mb", "path_bytes", "fifo_bytes")


def load(path):
    outcomes, hashes = {}, {}
    with gzip.open(path, "rt") as raw:
        for line in raw:
            row = json.loads(line)
            seed = row.get("seed")
            if seed not in TRAIN or row["split"] != "train":
                continue
            if row["kind"] == "episode":
                hashes[seed] = row["radio_sha256"], row["input_sha256"]
            if row["kind"] == "candidate" and row["arm"] in ARMS:
                key = seed, row["branch"], row["window_ms"], row["arm"], tuple(row["knobs"])
                if key in outcomes:
                    raise ValueError(f"Duplicate train row {key} in {path}")
                outcomes[key] = tuple(row[f] for f in FIELDS)
    if set(hashes) != TRAIN or len(outcomes) != len(TRAIN) * 2 * 2 * 192:
        raise ValueError(f"Incomplete training record {path}")
    return outcomes, hashes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path)
    parser.add_argument("current", type=Path)
    args = parser.parse_args()
    intersections = sorted({p.name for p in args.previous.glob("*.jsonl.gz")} &
                           {p.name for p in args.current.glob("*.jsonl.gz")})
    if not intersections:
        raise ValueError("No cells in common")
    checks = Counter()
    for name in intersections:
        old, old_hash = load(args.previous / name)
        new, new_hash = load(args.current / name)
        if new_hash != old_hash or set(old) != set(new):
            raise ValueError(f"Changed CRN or baseline grid in {name}")
        for key, values in old.items():
            for field, a, b in zip(FIELDS, values, new[key], strict=True):
                if a != b and (a is None or b is None or abs(a - b) > 1e-10):
                    raise ValueError(f"Changed baseline {field} in {name} {key}: {a}, {b}")
        print(f"{name}: {len(old_hash)} input/radio pairs and {len(old)} baseline rows match")
        checks.update(cells=1, common_seed_pairs=len(old_hash), baseline_rows=len(old))
    print(json.dumps(checks, sort_keys=True))


if __name__ == "__main__":
    main()

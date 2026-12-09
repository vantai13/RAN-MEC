"""Frozen P1 codec and certificate on fresh matched burst/recovery shapes."""
from __future__ import annotations

import hashlib
import itertools
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
P1 = ROOT.with_name("2026-12-07_huong3_p1")
sys.path.insert(0, str(P1))

from p1 import (
    BURST, CUT, HEADER, HORIZON, MIN_COUNT, RATE, SLOT, T,
    accepts_arrivals, certify, envelope, packet_misses, serialize, unpack_profile,
)

BURSTS = (("rising", (1, 2)), ("front_pair", (2, 0, 1)),
          ("back_pair", (1, 0, 2)), ("plateau", (1, 1, 1)))
RECOVERIES = (("fast_decay", (5, 4, 3)), ("slow_ramp", (3, 4, 5)),
              ("two_pulses", (5, 2, 5)))
ALIGNMENTS = tuple(range(-3, 4))
SPLITS = {"base": (3, 3), "edge": (4, 3), "ran": (3, 4)}
FACTORS = ("burst_shape", "recovery_shape", "outage_slots", "outage_floor",
           "deadline_slots", "backlog", "clock_radius")
PANEL_SIZE = 4032


def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def verify_lock():
    for line in (ROOT / "lock.sha256").read_text(encoding="utf-8").splitlines():
        expected, path = line.split(maxsplit=1)
        if digest(ROOT / path) != expected:
            raise RuntimeError(f"Input changed: {path}")


def coordinates():
    choices = itertools.product(BURSTS, RECOVERIES, (2, 4), (0, 1),
                                (2, 3, 4), (0, 2), (0, 1))
    for group_id, ((burst, excess), (recovery, curve), outage, dip, deadline, q, radius) in enumerate(choices):
        floor = [3] * HORIZON
        stop = CUT + outage
        floor[CUT:stop] = [dip] * outage
        floor[stop:stop + len(curve)] = curve
        actual_service = [value + int(t % 4 == 3) for t, value in enumerate(floor)]
        for i, alignment in enumerate(ALIGNMENTS):
            arrivals = [2] * T
            start = CUT + alignment
            for offset, value in enumerate(excess):
                arrivals[start + offset] += value
            yield {
                "id": len(ALIGNMENTS) * group_id + i, "group": group_id,
                "alignment_slots": alignment, "burst_shape": burst, "recovery_shape": recovery,
                "outage_slots": outage, "outage_floor": dip, "deadline_slots": deadline,
                "backlog": q, "clock_radius": radius, "true_shift": 0,
                "arrivals": arrivals, "peaks": arrivals.copy(), "floor": floor,
                "actual_service": actual_service,
            }


def fits(row):
    floor = tuple(row["floor"])
    caps = tuple(row["peaks"])
    radius, backlog, deadline = (row[key] for key in ("clock_radius", "backlog", "deadline_slots"))
    full = envelope(caps)
    arrivals = row["arrivals"]
    if not accepts_arrivals(full, arrivals, MIN_COUNT):
        raise ValueError(f"invalid arrival contract for case {row['id']}")
    if not all(s >= f for s, f in zip(row["actual_service"], floor, strict=True)):
        raise ValueError(f"invalid service contract for case {row['id']}")
    misses = packet_misses(arrivals, row["actual_service"], backlog, deadline)
    uncompressed = certify(full, floor, radius, backlog, deadline)
    assert misses <= uncompressed
    fits_by_split = {}
    for name, (edge, ran) in SPLITS.items():
        edge_msg, ran_msg = serialize(row["id"], caps, floor, radius, backlog, edge, ran)
        count = len(edge_msg) + len(ran_msg)
        assert count == (64 if name == "base" else 68)
        assert SLOT.unpack_from(edge_msg, HEADER.size) == (RATE, BURST)
        ep = unpack_profile(edge_msg[HEADER.size + SLOT.size:], T)
        rp = unpack_profile(ran_msg[HEADER.size:], HORIZON)
        closed = envelope(ep)
        assert all(rec <= old for rec, old in zip(rp, floor, strict=True))
        assert all(x >= y for e, f in zip(closed, full, strict=True)
                   for x, y in zip(e, f, strict=True))
        bound = certify(closed, rp, radius, backlog, deadline)
        assert bound >= uncompressed
        fits_by_split[name] = {
            "bound": bound, "bytes": count, "approve": bound * 20 <= MIN_COUNT,
            "edge_wire": edge_msg.hex(), "ran_wire": ran_msg.hex(),
        }
    return {
        "eligible": sum(arrivals), "n_min": MIN_COUNT, "actual_misses": misses,
        "safe": misses * 20 <= sum(arrivals), "uncompressed": uncompressed,
        "splits": fits_by_split,
    }


def main():
    verify_lock()
    target = ROOT / "raw.jsonl"
    hash_target = ROOT / "raw.sha256"
    if target.exists() or hash_target.exists():
        raise FileExistsError("Raw output or receipt already exists. Inspect the saved run.")
    with target.open("x", encoding="utf-8") as raw:
        for n, row in enumerate(coordinates(), start=1):
            raw.write(json.dumps({**row, **fits(row)}, separators=(",", ":")) + "\n")
    assert n == PANEL_SIZE
    with hash_target.open("x", encoding="utf-8") as receipt:
        receipt.write(f"{digest(target)}  {target.name}\n")
    print(f"Generated and hashed {n} locked coordinates.")


if __name__ == "__main__":
    main()

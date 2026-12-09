"""Extract frozen P5 inputs and check actual ns-3 whole-packet FIFO output."""
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
RAW = ROOT.parents[1] / "2026-12-07_huong3_p5" / "evaluation.jsonl"
DEADLINES = (4, 8, 12)
METHODS = ("64/slot", "64/block", "64/cap")


def take_shift(native, shift):
    return [native[i - shift] if 0 <= i - shift < len(native) else 0 for i in range(len(native))]


def inputs():
    subprocess.run(["sha256sum", "-c", "inputs.sha256"], cwd=ROOT, check=True, stdout=sys.stderr)
    with RAW.open() as file:
        yield from map(json.loads, file)


def prepare():
    for row in inputs():
        plan = row["plan"]
        capacity = take_shift(row["native"], plan["offset"])
        arrivals = plan["arrivals"]
        print(plan["id"], plan["backlog"], len(arrivals), len(capacity), *arrivals, *capacity)


def audit():
    events = defaultdict(list)
    path = ROOT / "packet_replay.csv"
    checksum = dict(tuple(reversed(line.split())) for line in
                    (ROOT / "packet_replay.sha256").read_text().splitlines())[path.name]
    with path.open("rb") as binary:
        assert hashlib.file_digest(binary, "sha256").hexdigest() == checksum
    with path.open() as file:
        for row in csv.DictReader(file):
            events[int(row["case"])].append((row["kind"], int(row["t"]), int(row["item"]), int(row["backlog"])))
    approvals = {d: {m: dict(correct=0, false=0, valid_false=0)
                     for m in ("full_reference", *METHODS)} for d in DEADLINES}
    comparisons = {d: dict(compliant=0, noncompliant=0) for d in DEADLINES}
    cases, packets, unused = 0, 0, 0
    for row in inputs():
        plan = row["plan"]
        case = events.pop(plan["id"])
        offered = [(slot, s, q) for kind, slot, s, q in case if kind == "offered"]
        arrivals = {k: slot for kind, slot, k, _ in case if kind == "in"}
        departures = {k: slot for kind, slot, k, _ in case if kind == "out"}
        assert len(arrivals) == sum(plan["arrivals"]) and set(arrivals) >= set(departures)
        assert list(departures) == list(range(len(departures)))
        assert [arrivals[k] for k in range(len(arrivals))] == [s for s, n in enumerate(plan["arrivals"]) for _ in range(n)]
        assert [capacity for _, capacity, _ in offered] == take_shift(row["native"], plan["offset"])
        assert offered[0][2] == plan["backlog"]
        unused += sum(cap > 0 and q == 0 and (t >= len(plan["arrivals"]) or not plan["arrivals"][t])
                      for t, cap, q in offered)
        cases += 1
        packets += len(arrivals)
        for d in DEADLINES:
            late = sum(k not in departures or departures[k] - slot + 1 > d for k, slot in arrivals.items())
            assert late == row["labels"][str(d)]["misses"]
            comply = late * 20 <= len(arrivals)
            comparisons[d]["compliant" if comply else "noncompliant"] += 1
            values = {m: (row["methods"][m]["bounds"][str(d)], row["methods"][m]["valid"]) for m in METHODS}
            values["full_reference"] = row["labels"][str(d)]["full_reference"], True
            for method, (bound, valid) in values.items():
                assert not valid or bound >= late, (plan["id"], method, d)
                approve = 20 * bound <= plan["floor_volume"]
                counts = approvals[d][method]
                counts["correct"] += approve and comply
                counts["false"] += approve and not comply
                counts["valid_false"] += valid and approve and not comply
    assert not events and cases == 600 and unused > 0
    result = {"cases": cases, "packets": packets, "offered_capacity_in_empty_slots": unused,
              "deadline_label_matches": cases * len(DEADLINES), "compliance": comparisons,
              "decisions_64byte_and_full": approvals}
    with (ROOT / "verified.json").open("x") as file:
        json.dump(result, file, indent=2)
        file.write("\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    {"prepare": prepare, "audit": audit}[sys.argv[1]]()

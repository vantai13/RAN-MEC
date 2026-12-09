"""Cross-check independent native analysis against the experiment scorer."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
raw_checked = json.loads((root / "safety/native_independent.json").read_text())
source = {}
for line in (root / "experiment/scored.jsonl").read_text().splitlines():
    row = json.loads(line)
    key = row["mode"], row["id"]
    assert key not in source
    source[key] = row

counts = {"episodes": 0, "deadlines": 0, "resource_slots": 0, "stage": {}}
for verified in raw_checked["episodes"]:
    row = source[verified["mode"], verified["id"]]
    assert (verified["n"], verified["q_tx"], verified["q_flight"],
            verified["planned_matches_ingress"], verified["floor_shortfalls"]) == (
            row["eligible"], row["q0_tx"], row["q0_in_flight"], row["valid_arrivals"], row["violations"]["slot_floor"])
    assert row["empty_slots"] == verified["empty_opportunities"]
    counts["resource_slots"] += row["slot_count"]
    counts["episodes"] += 1
    for d, checked in verified["deadlines"].items():
        score = row["decisions"][d]
        assert (score["misses"], score["compliant"], score["bound"], score["pass_bound"]) == (
            checked["native_misses"], checked["native_compliant"], checked["advertised_bound"], checked["nominal_approve"])
        counts["deadlines"] += 1
    counts["stage"][row["mode"]] = counts["stage"].get(row["mode"], 0) + row["bsr_checks"]

assert counts["episodes"] == len(source) == 72
assert counts["deadlines"] == 216
print(json.dumps(counts, indent=2))

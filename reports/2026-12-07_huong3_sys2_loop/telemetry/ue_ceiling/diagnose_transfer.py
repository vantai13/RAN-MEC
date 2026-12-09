"""Explain issued contract violations after grading, without changing the frozen rule."""
from collections import Counter
import csv
import json
from math import log10
from pathlib import Path

from capture import NATIVE, SYS2


def main():
    summary = json.loads(Path("heldout_results.json").read_text())
    eligible = set(summary["issued_ids"])
    manifest = {row["id"]:row for row in json.loads((NATIVE/"heldout/manifest.json").read_text())}
    failures = {}
    with (SYS2/"frontier/eval01/heldout_decisions.jsonl").open() as decisions:
        for line in decisions:
            result = json.loads(line)
            rid = result["id"]
            if not (result["arm"] == "static_3_3" and result["deadline"] == 12
                    and rid in eligible and not result["valid"]):
                continue
            row = manifest[rid]
            with (Path("raw_heldout")/f"{rid:03d}.telemetry.csv").open() as sidecar:
                min_rsrp = min(10*log10(float(m["rsrp_w"]))+30 for m in csv.DictReader(sidecar)
                               if int(m["t_ns"]) >= 290_000_000)
            failures[rid] = {"late":result["tail"].get("late",0),"floor_short":result["floor"]["short"],
                             "false_approval":bool(result["approve"] and result["compliant"] is False),
                             "distance_lab_m":row["distance"],"offered_rate":row["rate"],"min_rsrp_dbm":min_rsrp}
    assert len(failures)==summary["guarded_static33"]["invalid_issued"]
    print(json.dumps({"invalid_issued":failures,
                      "invalid_distance_lab_hist":dict(Counter(m["distance_lab_m"] for m in failures.values())),
                      "joint_floor_and_tail_failure":sum(m["late"]>0 and m["floor_short"]>0 for m in failures.values())},
                     indent=2))


if __name__ == "__main__":
    main()

"""Replay the frozen FIX2 tuned pilot on legacy, separate and shared inter-edge links."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from dataclasses import replace
import gzip
import json
from pathlib import Path

from p3m.coupling import Evaluation
from p3m.ladder import cell_for
from p3m.ladder_calibration import BACKGROUND_PROCESSING_MS_PER_MB, paths
from p3m.ladder_link import iterative_transfers
from p3m.migration import slots
from p3m.mobility import SLOT_MS, Plan


def v2_wire(ep, arm, row):
    plan = Plan(**row["plan"])
    cell = ep.cell
    cold, warp = paths(cell.family)
    path = cold
    transfers = ()
    if arm == "L4":
        if "two_step" in plan.reason:
            path = warp
        if plan.copy_start < plan.ho:
            rate = 1 / (BACKGROUND_PROCESSING_MS_PER_MB + 8 / cell.bw)
            transfers = ((plan.copy_start, min(cell.size, (plan.ho - plan.copy_start) * SLOT_MS * rate), rate),)
    elif plan.copy_start < plan.commit:
        transfers = iterative_transfers(ep, plan.copy_start, plan.commit)
    residual = plan.copied_mb - sum(entry[1] for entry in transfers)
    # The old pilot has no wrong hints. A wrong REF would also need its discarded copy.
    if row["wrong_mb"] and arm != "L4":
        raise ValueError("Unexpected wrong REF hint in FIX2")
    if residual > 1e-9:
        transfers += ((plan.commit + int(path.fixed_ms / SLOT_MS), residual, path.rate(cell.bw)),)
    return replace(plan, state_transfers=transfers)


def audit(path):
    with gzip.open(path, "rt") as stream:
        rows = [json.loads(line) for line in stream]
    header = rows[0]
    cfg = dict(header["configuration"])
    for name in ("size", "dynamic", "accuracy"):
        cfg.pop(name)
    cell = cell_for(**cfg)
    tuned = next(row["configurations"] for row in rows if row["kind"] == "tuned")
    output = []
    for seed in (88100, 88101):
        evaluations = {mode: Evaluation(cell, seed, "slot", link_mode=mode, measure_link=True,
                                        legacy_link_route=True)
                       for mode in ("legacy", "separate", "shared")}
        for row in rows:
            if (row["kind"] != "candidate" or row["split"] != "pilot" or row["seed"] != seed
                    or row["window_ms"] != 200 or [row["arm"], row["knobs"]] != tuned[row["arm"]]):
                continue
            plan = v2_wire(evaluations["legacy"].ep, row["arm"], row)
            row_out = dict(cell=header["cell"], region=header["region"], seed=seed, arm=row["arm"],
                           offered=row["offered"])
            for mode, evaluation in evaluations.items():
                score = evaluation.score(plan)[1]
                row_out[mode] = score.met
            if row_out["legacy"] != row["met"]:
                raise AssertionError(("FIX2 score changed", row_out, row["met"]))
            stats = evaluations["shared"].link_stats[evaluations["shared"].score_key(plan)]
            output.append(dict(row_out, **stats))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    args = parser.parse_args()
    with ProcessPoolExecutor(max_workers=7) as workers:
        rows = [row for chunk in workers.map(audit, sorted(args.raw.glob("*.jsonl.gz"))) for row in chunk]
    if len(rows) != 84:
        raise ValueError(f"Expected 7 cells × 2 seeds × 6 arms, got {len(rows)}")
    import sys

    writer = csv.DictWriter(sys.stdout, fieldnames=tuple(rows[0]))
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()

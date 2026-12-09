"""Recompute the signed-loss pilot witnesses with the paired slot trace."""

import argparse
import csv
import json
from pathlib import Path

from p3m.migration import slots
from runs.r1a import SeedRun, read_manifest
from runs.r1a_config import scenario


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    witnesses = []
    for cell in read_manifest(args.raw / "manifest.csv"):
        with (args.raw / f"{cell.id}.csv").open(newline="") as stream:
            rows = [r for r in csv.DictReader(stream) if r["split"] == "test" and r["window_ms"] == "200"
                    and r["selected"] == "1" and not r["policy"].startswith("OR") and int(r["loss"]) < 0]
        for row in rows:
            run = SeedRun(cell, scenario(cell), int(row["seed"]), "slot")
            plan = run.plan(row["policy"], tuple(map(float, filter(None, row["params"].split("/")))))
            ingress = run.ingress(plan)
            weight = float(row["weight"])
            ctrl, rivals_ctrl, _ = run.outcome(run.nominal_ingress, weight)
            arm, rivals_arm, _ = run.outcome(ingress, weight)
            assert all(b is None or b >= a for a, b in zip(run.nominal_ingress, ingress, strict=True))
            cohort = []
            for i, (release, size, frame) in enumerate(run.source):
                if plan.commit <= release <= plan.commit + slots(200, run.slot):
                    met_a, met_b = ctrl[i+1] - ctrl[i], arm[i+1] - arm[i]
                    cohort.append(dict(frame=frame, release_slot=release, bytes=size,
                                       control_ingress_slot=run.nominal_ingress[i], cutover_ingress_slot=ingress[i],
                                       control_met=met_a, cutover_met=met_b))
            assert (sum(r["control_met"] for r in cohort), sum(r["cutover_met"] for r in cohort)) == (
                int(row["control"]), int(row["met"]))
            assert run.evaluate(plan, {100: weight, 200: weight})[200]["loss"] == int(row["loss"])
            witnesses.append(dict(cell=cell.id, seed=run.seed, policy=row["policy"], slot_ms=run.slot,
                                  load=run.realized, attainable=run.attained, weight=weight, loss=row["loss"],
                                  rival_met_control=row["competitor_control"], rival_met_cutover=row["competitor_met"],
                                  rival_offered=row["competitor_offered"], no_protected_ingress_advanced=True,
                                  source_omissions=sum(at is None for at in ingress), frames=cohort))
    args.output.write_text(json.dumps(witnesses, indent=2) + "\n")
    print(f"signed pilot rows replayed={len(witnesses)}")


if __name__ == "__main__":
    main()

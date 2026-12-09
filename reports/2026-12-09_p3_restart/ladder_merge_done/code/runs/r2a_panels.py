"""Create small paired panels from the finished premise and deliberate factor contrasts."""

import argparse
import csv
from dataclasses import asdict, replace
from itertools import product
import json
from pathlib import Path

from p3m.mobility import Cell
from runs.r2a import cell_id, load_cells


def deep_panel(premise, first):
    cells = {cell_id(c): c for c in load_cells(premise/"manifest.jsonl")}
    keep = {cell_id(c): c for c in load_cells(first)}
    with (premise/"cells.csv").open(newline="") as stream:
        outcomes = [r for r in csv.DictReader(stream) if r["window_ms"] == "200" and
                    int(r["attainable_n"]) >= 2 and r["H_joint"]]
    by_loss = sorted(outcomes, key=lambda r: (-float(r["baseline_loss"]), -int(r["attainable_n"])))
    by_headroom = sorted(outcomes, key=lambda r: -float(r["H_joint"]))
    by_low = sorted(outcomes, key=lambda r: (float(r["H_joint"]), -int(r["attainable_n"])))
    for candidates, accept in (
            (by_loss, lambda c: c.region == "source_anchored"),
            (by_loss, lambda c: c.size == 50),
            (by_headroom, lambda c: c.speed >= 30 and c.rivals == 1),
            (by_low, lambda c: c.interruption == 0 and c.rivals == 1)):
        found = next((r["cell"] for r in candidates if r["cell"] not in keep and accept(cells[r["cell"]])), None)
        if found:
            keep[found] = cells[found]
    return list(keep.values())


def mechanism_panel():
    # The copy-time/lead and speed tests share all other factors by construction.
    base = Cell(env="uma", fps=90, budget=15, cross=10, load=.9, rivals=1)
    for size, lead, speed, interruption in product((2.3, 10, 50), (50, 100, 200), (3, 30, 60), (0, 20)):
        yield replace(base, size=size, lead=lead, speed=speed, interruption=interruption)
    # Radio link failure, wrong-hint and dirty-burst extremes, with an M10-matched LOS sensitivity.
    for speed, (qout, t310, reestablish), (env, los), (accuracy, burst) in product(
            (3, 60), ((-9, 200, 50), (-3, 50, 200)), (("umi", True), ("uma", False)), ((.85, 2), (.97, 0))):
        yield replace(base, size=10, lead=50, speed=speed, qout=qout, t310=t310, reestablish=reestablish,
                      env=env, los=los, accuracy=accuracy, burst=burst)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("out", type=Path)
    cli.add_argument("--premise", type=Path)
    cli.add_argument("--slot-first", type=Path)
    args = cli.parse_args()
    cells = deep_panel(args.premise, args.slot_first) if args.premise else mechanism_panel()
    with args.out.open("x") as stream:
        for c in cells:
            stream.write(json.dumps(asdict(c)) + "\n")


if __name__ == "__main__":
    main()

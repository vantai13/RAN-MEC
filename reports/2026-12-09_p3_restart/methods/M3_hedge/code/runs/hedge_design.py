"""Construct the exploration manifest without inspecting any evaluation result."""

import argparse
from collections import Counter
from dataclasses import asdict
import json
from pathlib import Path

from runs.ladder import cell_id, design, PILOT_CELLS


def selection():
    main = [cell for cell in design("main_carmap")]
    sensitivity = list(design("sensitivity"))
    picked = []
    anchors = [cell for cell in PILOT_CELLS if cell.region == "sourced_profiles"]
    # Four per profile/environment. Prefer underrepresented design levels.
    # Include the three known manifest controls, irrespective of their scores.
    for profile in ("carmap23", "carmap43", "carmap54"):
        for env in ("uma", "umi"):
            stratum = [cell for cell in main if (cell.profile, cell.env) == (profile, env)]
            selected = [cell for cell in anchors if cell in stratum]
            for _ in range(4 - len(selected)):
                counts = [Counter(getattr(c, key) for c in selected)
                          for key in ("speed", "fps", "budget", "cross")]
                selected.append(min((cell for cell in stratum if cell not in selected),
                                    key=lambda cell: (
                                        sum(count[getattr(cell, key)] for count, key in zip(
                                            counts, ("speed", "fps", "budget", "cross"), strict=True)),
                                        sum(getattr(other, key) == getattr(cell, key)
                                            for other in picked for key in ("speed", "fps", "budget", "cross")),
                                        cell_id(cell))))
            picked.extend(selected)

    # Hard strata overlap. Include the single stress cell, both extremes of
    # the lead sweep and the nominal lead, and SimApp 100% at 1 Gb/s across
    # environments, speeds and budgets. The 10 Gb/s controls remain matched.
    stress = next(c for c in sensitivity if c.panel == "radio_stress")
    hard = [stress]
    hard.extend(c for c in sensitivity if c.profile == "carmap54" and (
        c.panel == "old_path20" or
        c.panel == "hint_sweep" and c.lead in (5, 100, 500)))
    hard.extend(c for c in sensitivity if c.profile == "sim100" and c.panel == "main" and
                ((c.speed, c.fps, c.budget, c.cross) in (
                    (3, 90, 15, 10), (30, 60, 10, 2), (60, 90, 20, 5))))
    hard.extend(c for c in sensitivity if c.profile == "sim100" and c.panel in ("link10", "old_path20"))
    assert len(picked) == 24 and len(hard) == 16 and len(set(picked + hard)) == 40

    main_largest = anchors[2]
    sim100 = next(c for c in PILOT_CELLS if c.profile == "sim100")
    largest_fast = next(c for c in hard if c.panel == "hint_sweep" and c.lead == 5 and c.trace_class == "misc")
    oracle_cells = (stress, main_largest, sim100, largest_fast)
    return [dict(cell=cell_id(c), region=c.region, configuration=asdict(c),
                 oracle=c in oracle_cells, timing=c in oracle_cells)
            for c in (*picked, *hard)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    with args.manifest.open("x") as source:
        json.dump(selection(), source, indent=2)
        source.write("\n")


if __name__ == "__main__":
    main()

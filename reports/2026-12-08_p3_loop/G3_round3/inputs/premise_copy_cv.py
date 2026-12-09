"""R3A-c premise test (Claude, 09/12/2026). Card: ../PREMISE_CARD_C.md. Run with PYTHONPATH=code_c.

Evaluates the static (h, commit rule) menu of decompose_headroom.py per (cell, seed) at W200 under a per-episode
copy-rate factor (P3_COPY_CV), for train seeds 18000-18009 and for the R3A-b test pairs. Writes one JSON line per pair.
usage: premise_copy_cv.py <cv> <out.jsonl> <workers> <cells_csv> <manifest> <raw_dir> [...]
"""
import csv
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

W = 200
HS = tuple(range(0, 321, 20))
RULES = ("now", "r1", "r2", "r3")
TRAIN = tuple(range(18000, 18010))


def commit_at(ep, start, earliest, rule):
    import numpy as np
    if rule == "now":
        return earliest
    copy, _ = ep.copy(start)
    k = int(rule[1])
    done = np.asarray(copy.completed)
    idx = np.flatnonzero(done[max(0, earliest-start):] >= k)
    return start + max(0, earliest-start) + int(idx[0]) if idx.size else ep.maximum_commit


def run(args):
    from p3m.coupling import Evaluation
    from p3m.migration import slots
    from p3m.mobility import SLOT_MS
    from p3m.readiness import copy_information
    from runs.r2a import cell_id
    cell, seed, weight, split = args
    item = Evaluation(cell, seed, "slot", weight)
    ep = item.ep
    start, wrong = copy_information(ep)
    widx = (100, 200).index(W)
    menu = {}
    for h in HS:
        requested = ep.anchor + slots(h, SLOT_MS)
        ho = ep.radio_interval(requested)[0]
        for rule in RULES:
            c = commit_at(ep, start, max(ho, start), rule)
            plan = ep.plan(requested, start, c, "menu", wrong)
            menu[f"{h}/{rule}"] = int(item.score(plan)[widx].met)
    return dict(cell=cell_id(cell), seed=seed, split=split, factor=ep.model.gb_s / cell.bw,
                first_copy_ms=ep.model.mb / ep.model.mb_ms, menu=menu)


def main(cv, out, workers, cells_csv, manifest, raws):
    os.environ["P3_COPY_CV"] = cv
    from runs.r2a import cell_id, load_cells
    from runs.r2a_score import load_checked
    target = {r["cell"] for r in csv.DictReader(open(cells_csv)) if r["window_ms"] == str(W) and int(r["n"]) >= 5
              and r["long"] == "1" and float(r["baseline_loss"] or 0) >= .5}
    raw = {}
    for f in raws:
        raw.update(load_checked(Path(f), False))
    cells = {cell_id(c): c for c in load_cells(Path(manifest))}
    jobs, weight = [], {}
    for (c, w, s), a in sorted(raw.items()):
        if c in target and w == W and a["NC"]["attainable"] == "1" and a["NC"]["zero_solo"] == "0" and "OR" in a:
            jobs.append((cells[c], s, float(a["NC"]["weight"]), "test"))
        if c in target and w == W:
            weight.setdefault(c, set()).add(float(a["NC"]["weight"]))
    assert all(len(v) == 1 for v in weight.values()), "weight must be one value per cell"
    jobs += [(cells[c], s, next(iter(weight[c])), "train") for c in sorted(target) for s in TRAIN]
    with ProcessPoolExecutor(int(workers)) as pool, open(out, "x") as f:
        for row in pool.map(run, jobs, chunksize=1):
            row["cv"] = float(cv)
            f.write(json.dumps(row, sort_keys=True) + "\n")
            f.flush()


if __name__ == "__main__":
    main(*sys.argv[1:6], sys.argv[6:])

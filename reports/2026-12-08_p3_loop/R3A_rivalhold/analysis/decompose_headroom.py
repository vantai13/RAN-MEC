"""POST-HOC exploration on already-seen R3A test seeds (Claude, 09/12/2026). Not a confirmation.

Decompose OR minus the train-tuned static hold (S_WAIT_P) on the W200 long-copy main-control loss cells:
A  = S_WAIT_P as selected on train (from raw)
B  = best single (h, commit rule) per cell over a rich static menu, chosen in hindsight on test (upper bound of static)
C  = best (h, commit rule) per seed over the same menu (adds per-seed adaptivity within the menu)
OR = oracle from raw.
Menu: requested HO h = anchor + {0, 20, ..., 320} ms, commit at max(ho, start) or at the first completion of copy round
k = 1, 2, 3 at or after max(ho, start).
usage: decompose_headroom.py <cells_csv> <manifest> <raw_dir> [...]
"""
import csv
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

import numpy as np

from p3m.coupling import Evaluation
from p3m.migration import slots
from p3m.mobility import SLOT_MS
from p3m.readiness import copy_information
from runs.r2a import cell_id, load_cells
from runs.r2a_score import load_checked

W = 200
HS = tuple(range(0, 321, 20))
RULES = ("now", "r1", "r2", "r3")


def commit_at(ep, start, earliest, rule):
    if rule == "now":
        return earliest
    copy, _ = ep.copy(start)
    k = int(rule[1])
    done = np.asarray(copy.completed)
    idx = np.flatnonzero(done[max(0, earliest-start):] >= k)
    return start + max(0, earliest-start) + int(idx[0]) if idx.size else ep.maximum_commit


def run(args):
    cell, seed, weight = args
    item = Evaluation(cell, seed, "slot", weight)
    ep = item.ep
    start, wrong = copy_information(ep)
    widx = (100, 200).index(W)
    out = {}
    for h in HS:
        requested = ep.anchor + slots(h, SLOT_MS)
        ho = ep.radio_interval(requested)[0]
        for rule in RULES:
            c = commit_at(ep, start, max(ho, start), rule)
            plan = ep.plan(requested, start, c, "menu", wrong)
            out[h, rule] = item.score(plan)[widx].met
    return cell_id(cell), seed, out


def main(cells_csv, manifest, raws):
    target = {r["cell"] for r in csv.DictReader(open(cells_csv)) if r["window_ms"] == str(W) and int(r["n"]) >= 5
              and r["long"] == "1" and float(r["baseline_loss"] or 0) >= .5}
    raw = {}
    for f in raws:
        raw.update(load_checked(Path(f), False))
    cells = {cell_id(c): c for c in load_cells(Path(manifest))}
    jobs, ref = [], {}
    for (c, w, s), a in raw.items():
        if c in target and w == W and a["NC"]["attainable"] == "1" and a["NC"]["zero_solo"] == "0" and "OR" in a:
            jobs.append((cells[c], s, float(a["NC"]["weight"])))
            ref[c, s] = (int(a["S_WAIT_P"]["met"]), int(a["OR"]["met"]), int(a[a["NC"]["incumbent"]]["met"]),
                         int(a["M_HOLD"]["met"]), int(a["B2A"]["met"]))
    with ProcessPoolExecutor(8) as pool:
        results = list(pool.map(run, jobs, chunksize=1))
    per_cell = {}
    for c, s, menu in results:
        per_cell.setdefault(c, []).append((s, menu))
    rows = []
    for c, items in per_cell.items():
        keys = items[0][1].keys()
        b_key = max(keys, key=lambda k: sum(m[k] for _, m in items))
        A = mean(ref[c, s][0] for s, _ in items)
        B = mean(m[b_key] for _, m in items)
        C = mean(max(m.values()) for _, m in items)
        OR = mean(ref[c, s][1] for s, _ in items)
        INC = mean(ref[c, s][2] for s, _ in items)
        HOLD = mean(ref[c, s][3] for s, _ in items)
        rows.append(dict(cell=c, n=len(items), A=A, B=B, C=C, OR=OR, INC=INC, HOLD=HOLD, best_static=f"{b_key[0]}ms/{b_key[1]}",
                         C_over_OR=int(C > OR)))
    with open(Path(cells_csv).parent/"claude_headroom_decomposition.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    m = lambda k: mean(r[k] for r in rows)
    print(f"cells {len(rows)}, pairs {sum(r['n'] for r in rows)}")
    print(f"mean met: INC {m('INC'):.2f}  A=S_WAIT_P {m('A'):.2f}  M_HOLD {m('HOLD'):.2f}  B=best static menu (hindsight per cell) {m('B'):.2f}  "
          f"C=best per seed in menu {m('C'):.2f}  OR {m('OR'):.2f}")
    print(f"B-A (richer static grid + hindsight cell choice) {m('B')-m('A'):.2f}; C-B (per-seed adaptivity in menu) {m('C')-m('B'):.2f}; "
          f"OR-C (outside menu) {m('OR')-m('C'):.2f}; cells with C>OR {sum(r['C_over_OR'] for r in rows)}")
    print("best static menu choice per cell:", sorted(r["best_static"] for r in rows))
    print("cells with C-B >= 0.5:", sum(r["C"]-r["B"] >= .5 for r in rows), "of", len(rows))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

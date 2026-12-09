"""Post-hoc follow-up to Gemini G3 points 3.2-3.4 (Claude, 09/12/2026 ~02:40). Seen seeds; descriptive only. Run with PYTHONPATH=code_b.

For the cv 0 menu (results/r3a_c/menu_cv0.jsonl):
1. re-select the train-chosen static A_train on ATTAINABLE train seeds only (runner rule `used`, runs/r2a.py line 132);
2. count menu actions with RLF > 0 on the 191 test pairs, and RLF of the chosen keys;
3. score the A_train plans for rival frames and compare with the incumbent and S_WAIT_P from raw (scorer formula
   competitor_pp = 100 * sum(rival_met - rival_met_inc) / sum(rival_offered)).
usage: premise_followup.py <menu_cv0.jsonl> <workers> <manifest> <raw_dir> [...]
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

HS = tuple(range(0, 321, 20))
RULES = ("now", "r1", "r2", "r3")
ORDER = [f"{h}/{r}" for h in HS for r in RULES]
W = 200


def plan_for(ep, key):
    import numpy as np
    from p3m.migration import slots
    from p3m.mobility import SLOT_MS
    from p3m.readiness import copy_information
    h, rule = key.split("/")
    start, wrong = copy_information(ep)
    requested = ep.anchor + slots(int(h), SLOT_MS)
    ho = ep.radio_interval(requested)[0]
    earliest = max(ho, start)
    if rule == "now":
        c = earliest
    else:
        copy, _ = ep.copy(start)
        done = np.asarray(copy.completed)
        idx = np.flatnonzero(done[max(0, earliest-start):] >= int(rule[1]))
        c = start + max(0, earliest-start) + int(idx[0]) if idx.size else ep.maximum_commit
    return ep.plan(requested, start, c, "menu", wrong)


def train_job(args):
    from p3m.mobility import EpisodeInputs
    cell, seed = args
    return seed, bool(EpisodeInputs(cell, seed).attainable)


def test_job(args):
    from p3m.coupling import Evaluation
    cell, seed, weight, keys = args
    item = Evaluation(cell, seed, "slot", weight)
    rlf_any = sum(int(plan_for(item.ep, k).rlf > 0) for k in ORDER)
    out = {}
    for k in keys:
        p = plan_for(item.ep, k)
        o = item.score(p)[(100, 200).index(W)]
        out[k] = dict(met=o.met, rival_met=o.rival_met, rival_offered=o.rival_offered, rlf=int(p.rlf))
    return seed, rlf_any, out


def main(menu_path, workers, manifest, raws):
    from runs.r2a import cell_id, load_cells
    from runs.r2a_score import load_checked
    rows = [json.loads(x) for x in open(menu_path)]
    cells = {cell_id(c): c for c in load_cells(Path(manifest))}
    raw = {}
    for f in raws:
        raw.update(load_checked(Path(f), False))
    target = sorted({r["cell"] for r in rows if r["split"] == "test"})
    train = [r for r in rows if r["split"] == "train"]
    with ProcessPoolExecutor(int(workers)) as pool:
        att = dict(zip([(r["cell"], r["seed"]) for r in train],
                       pool.map(train_job, [(cells[r["cell"]], r["seed"]) for r in train], chunksize=1)))
        att = {k: v[1] for k, v in att.items()}
        choice = {}
        for c in target:
            menus_all = [r["menu"] for r in train if r["cell"] == c]
            menus_att = [r["menu"] for r in train if r["cell"] == c and att[c, r["seed"]]] or menus_all
            pick = lambda ms: max(ORDER, key=lambda k: (sum(m[k] for m in ms), -ORDER.index(k)))
            choice[c] = (pick(menus_all), pick(menus_att), sum(att[c, r["seed"]] for r in train if r["cell"] == c))
        tests = [r for r in rows if r["split"] == "test"]
        jobs = []
        for r in tests:
            a = raw[r["cell"], W, r["seed"]]
            keys = sorted(set(choice[r["cell"]][:2]) | {max(ORDER, key=lambda k: (r["menu"][k], -ORDER.index(k)))})
            jobs.append((cells[r["cell"]], r["seed"], float(a["NC"]["weight"]), keys))
        results = list(pool.map(test_job, jobs, chunksize=1))
    print("cells", len(target), "test pairs", len(tests), "attainable train seeds per cell", sorted(v[2] for v in choice.values()))
    print("cells where A_train changes with the attainable filter:", sum(v[0] != v[1] for v in choice.values()))
    print("test pairs with at least one RLF menu action:", sum(x[1] > 0 for x in results), "of", len(results),
          "; total RLF menu actions", sum(x[1] for x in results))
    per = {}
    for r, (seed, _, out) in zip(tests, results, strict=True):
        assert seed == r["seed"]
        a = raw[r["cell"], W, r["seed"]]
        inc, sw = a[a["NC"]["incumbent"]], a["S_WAIT_P"]
        best = max(ORDER, key=lambda k: (r["menu"][k], -ORDER.index(k)))
        for k in out:
            assert out[k]["met"] == r["menu"][k], (r["cell"], r["seed"], k)
        a0, a1 = choice[r["cell"]][:2]
        per.setdefault(r["cell"], []).append(dict(
            met_all=out[a0]["met"], met_att=out[a1]["met"], met_inc=int(inc["met"]), met_sw=int(sw["met"]),
            riv_all=out[a0]["rival_met"], riv_att=out[a1]["rival_met"], riv_inc=int(inc["rival_met"]), riv_sw=int(sw["rival_met"]),
            off=out[a1]["rival_offered"], rlf_att=out[a1]["rlf"], rlf_best=out[best]["rlf"]))
    print("RLF of chosen A_train (attainable) plans:", sum(x["rlf_att"] for v in per.values() for x in v),
          "; RLF of per-seed best plans:", sum(x["rlf_best"] for v in per.values() for x in v))
    print("cell | A_train(all) A_train(att) | A_att - S_WAIT_P | rival pp A_att vs inc | S_WAIT_P vs inc")
    agg = []
    for c in target:
        v = per[c]
        off = sum(x["off"] for x in v)
        pp = lambda key, ref: 100*sum(x[key]-x[ref] for x in v)/off if off else 0.
        g = mean(x["met_att"]-x["met_sw"] for x in v)
        agg.append((g, pp("riv_att", "riv_inc"), pp("riv_sw", "riv_inc"), mean(x["met_att"]-x["met_inc"] for x in v)))
        print(f"{c[:40]} | {choice[c][0]:>7} {choice[c][1]:>7} | {g:6.2f} | {agg[-1][1]:6.2f} | {agg[-1][2]:6.2f}")
    print(f"mean A_train(att) - S_WAIT_P {mean(x[0] for x in agg):.2f}, cells >=0.5 {sum(x[0] >= .5 for x in agg)}/25, <0 {sum(x[0] < 0 for x in agg)}/25")
    print(f"mean A_train(att) - incumbent {mean(x[3] for x in agg):.2f}")
    print(f"rival pp vs incumbent: A_train(att) mean {mean(x[1] for x in agg):.2f}, cells < -1 pp {sum(x[1] < -1 for x in agg)}/25; "
          f"S_WAIT_P mean {mean(x[2] for x in agg):.2f}, cells < -1 pp {sum(x[2] < -1 for x in agg)}/25")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])

"""Summarize R3A-c menus (Claude, 09/12/2026). Card: ../PREMISE_CARD_C.md.
usage: premise_summary.py <cv0.jsonl> <cv025.jsonl> <cv05.jsonl>
"""
import json
import sys
from statistics import mean, median, pstdev

HS = tuple(range(0, 321, 20))
RULES = ("now", "r1", "r2", "r3")
ORDER = [f"{h}/{r}" for h in HS for r in RULES]


def summarize(path):
    rows = [json.loads(x) for x in open(path)]
    cells = sorted({r["cell"] for r in rows if r["split"] == "test"})
    out = []
    for c in cells:
        train = [r["menu"] for r in rows if r["cell"] == c and r["split"] == "train"]
        test = [r["menu"] for r in rows if r["cell"] == c and r["split"] == "test"]
        a_key = max(ORDER, key=lambda k: (sum(m[k] for m in train), -ORDER.index(k)))
        b_key = max(ORDER, key=lambda k: (sum(m[k] for m in test), -ORDER.index(k)))
        A = mean(m[a_key] for m in test)
        B = mean(m[b_key] for m in test)
        C = mean(max(m.values()) for m in test)
        out.append(dict(cell=c, n=len(test), n_train=len(train), A_train=A, B=B, C=C, a_key=a_key, b_key=b_key))
    factors = [r["factor"] for r in rows if r["split"] == "test"]
    return out, factors


def main(paths):
    res = {}
    for p in paths:
        rows, factors = summarize(p)
        cv = json.loads(open(p).readline())["cv"]
        res[cv] = rows
        m = lambda k: mean(r[k] for r in rows)
        gap = [r["C"] - r["A_train"] for r in rows]
        print(f"cv {cv}: cells {len(rows)} pairs {sum(r['n'] for r in rows)} train {sum(r['n_train'] for r in rows)} "
              f"factor median {median(factors):.3f} min {min(factors):.3f} max {max(factors):.3f} mean {mean(factors):.3f} "
              f"cv {pstdev(factors)/mean(factors):.3f} at floor {sum(abs(f-.72) < 1e-9 for f in factors)}/{len(factors)}")
        print(f"  mean A_train {m('A_train'):.2f}  B {m('B'):.2f}  C {m('C'):.2f}  C-A_train {mean(gap):.2f}  "
              f"B-A_train {m('B')-m('A_train'):.2f}  C-B {m('C')-m('B'):.2f}")
        print(f"  cells C-A_train>=1: {sum(g >= 1 for g in gap)}/{len(rows)}  >=0.5: {sum(g >= .5 for g in gap)}/{len(rows)}")
        print(f"  A_train keys: {sorted(r['a_key'] for r in rows)}")
    if len(res) == 3:
        cv0, cv5 = res[min(res)], res[max(res)]
        d = mean(r["C"] - r["A_train"] for r in cv5) - mean(r["C"] - r["A_train"] for r in cv0)
        hits = sum(r["C"] - r["A_train"] >= 1 for r in cv5)
        print(f"card: cv0.5 cells C-A_train>=1 {hits}/25 (need >=9); increase over cv0 {d:.2f} (need >=0.5) -> "
              f"{'GO' if hits >= 9 and d >= .5 else 'NO-GO'}")


if __name__ == "__main__":
    main(sys.argv[1:])

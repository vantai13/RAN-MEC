"""Audit M3 candidate identities, oracle union, and scores from raw on disk."""

import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import gzip
import json
from math import isclose
from pathlib import Path


ARMS = ("L0", "L1", "L2", "L3", "L4", "L5")
BASES = ("L4", "L5")
FALLBACKS = ("cold", "stay", "pre1", "pre2", "pre3")
TRAIN = range(18000, 18010)
EVAL = range(58000, 58010)
SEEDS = (*TRAIN, *EVAL)
BRANCHES = ("correct", "wrong")
SWEEP = ("0.5", "0.6", "0.7", "0.8", "0.9", "Fig9")
WINDOWS = (100, 200)


def cell_raw(path, spec):
    candidates = defaultdict(dict)
    oracle = defaultdict(dict)
    with gzip.open(path, "rt") as source:
        metadata = json.loads(next(source))
        for field, value in spec.items():
            assert metadata[field] == value, (path, field)
        for line in source:
            row = json.loads(line)
            kind = row["kind"]
            if kind not in ("candidate", "extended_oracle", "union_oracle"):
                continue
            episode = row["seed"], row["branch"], row["window_ms"]
            if kind == "candidate":
                key = row["arm"], tuple(row["knobs"])
                assert key not in candidates[episode], key
                candidates[episode][key] = row
            else:
                assert kind not in oracle[episode]
                oracle[episode][kind] = row
    assert set(candidates) == {(s, b, w) for s in SEEDS for b in BRANCHES for w in WINDOWS}
    expected_oracle = {(s, b, w) for s in EVAL for b in BRANCHES for w in WINDOWS} if spec["oracle"] else set()
    assert set(oracle) == expected_oracle
    return candidates, oracle


def checks(candidates, oracle, counter):
    exemplar = candidates[TRAIN[0], "correct", 200]
    published = tuple(k for k in exemplar if k[0] in ARMS)
    assert Counter(k[0] for k in published) == dict.fromkeys(ARMS, 24)
    menu = tuple(k for k in exemplar if k[0].startswith("H-"))
    assert 10 <= len(menu) <= 20 and len(exemplar) == len(published) + len(menu)
    for episode, options in candidates.items():
        _, branch, _ = episode
        assert set(options) == set(exemplar)
        for key in menu:
            _, arm, fallback = key[0].split("-")
            base = options[arm, key[1]]
            hedge = options[key]
            if branch == "correct" or fallback == "cold" or base["hint_slot"] is None:
                def scored(row):
                    return json.dumps({k: v for k, v in row.items() if k not in ("arm", "knobs")})
                assert scored(base) == scored(hedge), (episode, key)
                counter["correct_identity" if branch == "correct" else "preserved_wrong_or_no_hint"] += 1
            else:
                original, plan = base["plan"], hedge["plan"]
                ho = original["ho"]
                prefix = [r for r in plan["state_transfers"] if r[0] < ho]
                assert prefix == [r for r in original["state_transfers"] if r[0] < ho]
                assert all(t + mb / rate / .5 <= ho + 1e-8 for t, mb, rate in prefix)
                for field in ("ho", "resume", "target_out", "target_back", "rlf", "hint_slot",
                              "early_freeze", "input_transfers", "wrong_mb"):
                    assert plan[field] == original[field], (episode, field, key)
                wrong = sum(row[1] for row in prefix) + sum(row[2] for row in plan["input_transfers"]) / 1_000_000
                assert isclose(wrong, plan["wrong_mb"], abs_tol=1e-9)
                counter["wrong_prefix"] += 1
        if episode in oracle:
            original = oracle[episode]["extended_oracle"]
            union = oracle[episode]["union_oracle"]
            assert max(options[key]["met"] for key in published) <= original["met"]
            best_h = max(options[key]["met"] for key in menu)
            assert max(original["met"], best_h) == union["met"]
            assert max(original["oracle_upper_bound"], best_h) == union["oracle_upper_bound"]
            assert union["oracle_exact"] == (union["met"] == union["oracle_upper_bound"])
            counter["union_checks"] += 1
    return published, menu


def score_cell(candidates, oracle, spec, summaries, counter):
    published, menu = checks(candidates, oracle, counter)

    def rank(options, p):
        def weight(key):
            return tuple(sum(prob * candidates[seed, branch, 200][key][field]
                             for seed in TRAIN for branch, prob in zip(BRANCHES, (p, 1-p), strict=True))
                         for field in ("met", "rival_met"))
        return max(options, key=weight)

    fig9 = Fraction(str(spec["configuration"]["accuracy"]))
    bases = {a: rank([k for k in published if k[0] == a], fig9) for a in BASES}
    deploy = [(f"H-{a}-{f}", bases[a][1]) for a in BASES for f in FALLBACKS]
    assert all(key in menu for key in deploy)
    for p_name in SWEEP:
        p = fig9 if p_name == "Fig9" else Fraction(p_name)
        picks = {a: rank([k for k in published if k[0] == a], p) for a in ARMS}
        picks["T"] = rank(tuple(picks.values()), p)
        picks["H"] = rank(deploy, p)
        for window in WINDOWS:
            for name in ("T", "H", "B", "O", "O_union"):
                if name.startswith("O") and not oracle:
                    continue
                scores = {}
                for branch in BRANCHES:
                    results = []
                    for seed in EVAL:
                        episode = seed, branch, window
                        if name.startswith("O"):
                            kind = "extended_oracle" if name == "O" else "union_oracle"
                            results.append(oracle[episode][kind])
                        elif name == "B":
                            results.append(max((candidates[episode][key] for key in published),
                                               key=lambda row: (row["met"], row["rival_met"])))
                        else:
                            results.append(candidates[episode][picks[name]])
                    scores[branch] = tuple(sum(row[field] for row in results) for field in ("met", "offered"))
                scores["weighted"] = tuple(p*a + (1-p)*b for a,b in zip(
                    scores["correct"], scores["wrong"], strict=True))
                for branch, (met, offered) in scores.items():
                    key = spec["cell"], p_name, window, name, branch
                    row = summaries[key]
                    for actual, expected in ((float(row["met"]), met), (float(row["offered"]), offered)):
                        assert isclose(actual, expected, abs_tol=1e-9), (key, actual, expected)
                    assert int(row["handovers"]) == len(EVAL)
                    counter["summary_comparisons"] += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("raw", type=Path)
    parser.add_argument("summary", type=Path)
    parser.add_argument("audit", type=Path)
    args = parser.parse_args()
    cells = json.loads(args.manifest.read_text())
    expected = {args.raw / (cell["cell"] + ".jsonl.gz") for cell in cells}
    assert set(args.raw.glob("*.jsonl.gz")) == expected
    with args.summary.open() as source:
        summaries = {(r["group"], r["p"], int(r["window_ms"]), r["policy"], r["branch"]): r
                     for r in csv.DictReader(source) if r["scope"] == "cell" and r["split"] == "evaluation"}
    counts = Counter(cells=len(cells), episode_pairs=len(cells)*len(SEEDS))
    for spec in cells:
        candidates, oracle = cell_raw(args.raw / (spec["cell"] + ".jsonl.gz"), spec)
        score_cell(candidates, oracle, spec, summaries, counts)
    with args.audit.open("x") as output:
        json.dump(counts, output, indent=2)
        output.write("\n")
    print("PASS", dict(counts), flush=True)


if __name__ == "__main__":
    main()

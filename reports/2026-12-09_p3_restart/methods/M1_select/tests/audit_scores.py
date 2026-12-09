"""Recompute T/S/E and audit scored choices directly from paired raw JSONL."""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import json
from pathlib import Path

PUBLISHED = {"L0", "L1", "L2", "L3", "L4", "L5"}
TRAIN = tuple(range(18000, 18010))
ALLOWED = set(TRAIN) | {88100, 88101} | set(range(58000, 58020))
BOTH = ("correct", "wrong")


def raw_label(row):
    return row["arm"] + ":" + "/".join(map(str, row["knobs"]))


def cell_id_list(items):
    found = set()
    for item in items or []:
        p = Path(item)
        if p.is_file():
            lines = p.read_text().splitlines()
            if lines and lines[0].split(",")[0] == "cell":
                found.update(r["cell"] for r in csv.DictReader(lines))
            else:
                found.update(s.strip() for s in lines if s.strip() and not s.startswith("#"))
        else:
            found.update(s for s in item.split(",") if s)
    return found


def load_cell(files):
    options = {}
    raw = {}
    oracles = {}
    episodes = {}
    metadata = None
    for path in files:
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt") as f:
            header = json.loads(next(f))
            if metadata is not None:
                assert metadata["configuration"] == header["configuration"]
            else:
                metadata = header
            for l in f:
                row = json.loads(l)
                if "seed" not in row:
                    continue
                seed = row["seed"]
                assert seed in ALLOWED
                if row["kind"] == "episode":
                    episodes[seed] = row
                elif row["kind"] in ("copy_based_oracle", "extended_oracle"):
                    name = "O" if row["kind"] == "extended_oracle" else "O_copy"
                    key = (seed, row["window_ms"], row["branch"], name)
                    assert key not in oracles
                    oracles[key] = row
                elif row["kind"] == "candidate" and row["arm"] in PUBLISHED | {"L1-ew", "REF"}:
                    choice = raw_label(row)
                    options.setdefault(choice, row["knobs"][:2])
                    key = (seed, row["window_ms"], row["branch"], choice)
                    assert key not in raw
                    raw[key] = row
    return metadata, options, raw, oracles, episodes


def close(x, y):
    return abs(float(x) - float(y)) < 1e-7


def run(args):
    ids = cell_id_list(args.cells)
    raw_files = defaultdict(list)
    for directory in args.raw_dir:
        root = directory / "raw" if (directory / "raw").is_dir() else directory
        for p in sorted(root.glob("*.jsonl*")) if root.is_dir() else [root]:
            if not p.name.endswith((".jsonl", ".jsonl.gz")):
                continue
            with (gzip.open if p.suffix == ".gz" else open)(p, "rt") as f:
                cell = json.loads(next(f))["cell"]
            if not ids or cell in ids:
                raw_files[cell].append(p)
    with (args.scores_dir / "episodes.csv").open() as f:
        predictions = defaultdict(list)
        for row in csv.DictReader(f):
            predictions[row["cell"]].append(row)
    assert raw_files.keys() == predictions.keys()
    if ids:
        assert raw_files.keys() == ids
    reference = {}
    if args.reference:
        with args.reference.open() as f:
            reference = {(r["cell"], int(r["seed"]), int(r["window_ms"]), r["branch"]): r
                         for r in csv.DictReader(f) if r["menu"] == "published"}
    total = Counter()
    regions = {}
    main = Counter()
    truth_sets = defaultdict(dict)
    for cell, files in sorted(raw_files.items()):
        meta, options, raw, oracle, episodes = load_cell(files)
        regions[cell] = meta["region"]
        w = round(meta["configuration"]["accuracy"] * 1000)
        published = [o for o in options if o.split(":")[0] in PUBLISHED]
        eligible = [o for o in options if not o.startswith("REF:") or o.endswith("/ready")]
        radios = {tuple(r) for r in options.values()}
        menu = {r: [a for a in eligible if tuple(options[a]) == r] for r in radios}
        audit_eval = [s for s in episodes if s in TRAIN or episodes[s]["split"] in ("pilot", "explore")]

        def weighted(seed, a, window):
            c, u = (raw[seed, window, b, a] for b in BOTH)
            return tuple(w * c[k] + (1000 - w) * u[k] for k in ("met", "rival_met"))

        pairs = list(dict.fromkeys(tuple(r) for r in options.values()))
        # Grid order comes from the first appearance of each option in the source raw.
        assert len(pairs) == 24 and len(published) == 144 and len(options) == 192
        memo = {}
        for seed in audit_eval:
            fitting = [s for s in TRAIN if s != seed]
            summed = {a: tuple(map(sum, zip(*(weighted(s, a, 200) for s in fitting))))
                      for a in options}
            t = max(published, key=summed.get)
            r = tuple(options[t])
            s = max(menu[r], key=summed.get)

            def best_hindsight(seeds, window, candidates):
                return [max(candidates, key=lambda a: weighted(v, a, window)) for v in seeds]

            def radio_score(k):
                return tuple(map(sum, zip(*(weighted(v, a, 200) for v, a in zip(
                    fitting, best_hindsight(fitting, 200, menu[k]), strict=True)))))

            r_best = max(pairs, key=radio_score)
            s_best = max(menu[r_best], key=summed.get)
            for win in (100, 200):
                e = best_hindsight([seed], win, menu[r])[0]
                e_best = best_hindsight([seed], win, menu[r_best])[0]
                memo[seed, win] = {"T": t, "S_r": s, "S_best": s_best, "E_r": e, "E_best": e_best}
            if meta["region"] == "sourced_profiles" and episodes[seed]["split"] == "pilot":
                main["T"] += weighted(seed, t, 200)[0]
                main["E"] += max(weighted(seed, a, 200)[0] for a in published)
                main["E_r"] += weighted(seed, memo[seed, 200]["E_r"], 200)[0]
                main["O"] += sum(oracle[seed, 200, b, "O"]["met"] * f
                                 for b, f in zip(BOTH, (w, 1000 - w), strict=True))
                truth_sets[cell][seed] = {a: weighted(seed, a, 200) for a in published}

        choices = {}
        for row in predictions[cell]:
            seed = int(row["seed"])
            win = int(row["window_ms"])
            b = row["branch"]
            method = row["method"]
            a = row["choice"]
            key = (seed, win, b)
            if method in {"O", "O_copy"}:
                observed = oracle[*key, method]
                assert a == observed["choice"] and observed["oracle_upper_bound"] >= observed["met"]
                assert close(row["oracle_upper"], observed["oracle_upper_bound"])
            else:
                observed = raw[*key, a]
                ext = oracle.get((*key, "O"))
                if ext is not None:
                    assert observed["met"] <= ext["met"] <= ext["oracle_upper_bound"]
                    total["extended_oracle_bounds"] += 1
                pair = tuple(options[a])
                assert row["radio"] == "/".join(map(str, pair))
                ref = raw[seed, 200, "correct", "L0:" + row["radio"]]["plan"]
                expected_slot = ref["hint_slot"] if ref["hint_slot"] is not None else ref["ho"]
                assert int(row["decision_slot"]) == expected_slot
                if method in memo[seed, win]:
                    assert a == memo[seed, win][method], (cell, seed, method, a, memo[seed, win][method])
                    total[method] += 1
                if method not in ("E_r", "E_best", "E_static_pair", "S_r_hindsight", "S_best_hindsight"):
                    lock_key = (row["protocol"], seed, method)
                    assert choices.setdefault(lock_key, a) == a
                if (row["protocol"] == "within" and method in ("rule", "knn", "ridge", "guard", "M1_frozen")):
                    changed = observed["plan"]
                    assert all(changed[k] == ref[k] for k in ("ho", "resume", "rlf", "target_back", "target_out"))
                    start = min(changed["copy_start"], changed["commit"])
                    assert start >= expected_slot
                    cap = weighted(seed, memo[seed, win]["E_r"], win)[0]
                    assert weighted(seed, a, win)[0] <= cap
                    total["local_constraints"] += 1
            for field in ("met", "offered", "rival_met", "blocking_ms", "inter_edge_mb", "service_freeze_ms"):
                val = observed[field]
                assert (row[field] == "" if val is None else close(row[field], val)), (cell, key, field, row)
                total["scores_and_costs"] += 1
            if row["split"] != "pilot":
                continue
            r = reference.get((cell, *key))
            if r and row["protocol"] == "within" and method in ("T", "O", "O_copy"):
                expected = {"T": "t_met", "O": "o_extended_met", "O_copy": "o_copy_met"}[method]
                assert close(row["met"], r[expected])
                total["h_split_reference"] += 1

    if len(truth_sets) == 3 and all(len(v) == 2 for v in truth_sets.values()):
        for data in truth_sets.values():
            main["S"] += max(sum(truth[a][0] for truth in data.values()) for a in next(iter(data.values())))
        assert main == {"T": 298328, "S": 303083, "E": 308793, "E_r": 305646, "O": 309787}
        print("CarMap main pilot W200 quantities in thousandths of a frame over 6 HO", dict(main))
    aggregate = defaultdict(lambda: [0.0] * 6)
    for cell, rows in predictions.items():
        for row in rows:
            region = row["region"]
            scopes = (("cell", cell), ("region", region), ("region", "all"))
            if region != "sourced_profiles":
                scopes += (("region", "sensitivity_all"),)
            for branch, prob in ((row["branch"], 1), ("weighted", float(row["branch_weight"]))):
                for scope, label in scopes:
                    key = (row["protocol"], row["split"], row["window_ms"], scope, label, row["method"], branch)
                    for i, name in enumerate(("met", "offered", "inter_edge_mb", "blocking_ms")):
                        aggregate[key][i] += float(row[name] or 0) * prob
                    aggregate[key][4] += prob
                    aggregate[key][5] += prob if row["blocking_ms"] else 0
    with (args.scores_dir / "scores.csv").open() as f:
        for row in csv.DictReader(f):
            key = tuple(row[n] for n in ("protocol", "split", "window_ms", "scope", "group", "method", "branch"))
            m, offered, mb, block, n, migrated = aggregate.pop(key)
            for field, val in (("frames", m), ("offered", offered), ("handovers", n),
                               ("migration_mass_ho", migrated), ("frames_per_ho", m / n),
                               ("blocking_ms_per_ho", block / n), ("inter_edge_mb_per_ho", mb / n)):
                assert close(row[field], val), (key, field, row[field], val)
                total["aggregate_fields"] += 1
    assert not aggregate
    transfer = args.scores_dir / "transfer_sources.csv"
    with (transfer.open() if transfer.exists() else open("/dev/null")) as f:
        for row in csv.DictReader(f):
            source_ids = set(row["nearest_three"].split("|")) | set(row["matched_cells"].split("|"))
            assert row["cell"] not in source_ids and source_ids <= raw_files.keys()
            eligible_sources = {c for c in regions if c != row["cell"] and
                                (row["protocol"] == "LOCO" or regions[c] != row["region"])}
            assert source_ids <= eligible_sources
            assert int(row["source_cells"]) == len(eligible_sources)
            assert int(row["source_train_seeds"]) == (9 if row["split"] == "train" else 10)
            total["transfer_source_lists"] += 1
    print("Audit checks", dict(sorted(total.items())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", nargs="+", required=True, type=Path)
    parser.add_argument("--cells", nargs="+")
    parser.add_argument("--scores-dir", type=Path, required=True)
    parser.add_argument("--reference", type=Path)
    run(parser.parse_args())

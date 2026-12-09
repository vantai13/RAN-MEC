"""Rescore saved diagnostic counts without importing simulator or scorer."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path("results")
POLICIES = tuple(f"P{i}" for i in range(7))
FIELDS = (
    "dataset", "app", "level", "weak_ues", "rank", "delta_db", "seeds",
    "policy", "met", "frames", "share_percent", "baseline", "gap_pp",
    "lc_prbs", "be_prbs", "miss_prbs", "miss_pct_cell_prb", "miss_pct_lc_prb",
    "jain_mean", "jain_defined_seeds", "dropped", "downshifted", "downshifted_met",
    "saved_bytes", "per_ue",
)


def percent(numerator, denominator):
    return 100 * numerator / denominator if denominator else None


def main():
    checks = Counter()
    cpu = 0
    output_rows = []
    all_good = Counter()
    for file in sorted(ROOT.glob("pilot_offset_*_rank_*.jsonl")):
        offset = int(file.stem.split("_")[2])
        summary = json.loads(file.with_suffix(".summary.json").read_text())
        raw_by_scenario = defaultdict(list)
        for line in file.read_text().splitlines():
            row = json.loads(line)
            cpu += row["cpu_s"]
            checks["windows"] += 1
            checks["oracle_milp"] += sum(row[p]["method"] == "milp" for p in ("O", "O_half"))
            key = tuple(row[field] for field in ("dataset", "app", "level", "lc_ues", "weak_ues", "rank"))
            raw_by_scenario[key].append(row)
            by_policy = row["results"]
            if row["weak_ues"] == 0:
                all_good["windows"] += 1
                all_good["p1_p2_p3_equal"] += len({by_policy[p][0]["met"]
                                                   for p in ("P1", "P2", "P3")}) == 1
                all_good["P3_drops"] += by_policy["P3"][0]["dropped"]
                all_good["requests"] += by_policy["P3"][0]["frames"]
            for policy in POLICIES:
                record = row["results"][policy][0]
                upper = row["O_half" if policy == "P6" else "O"]
                assert record["frames"] == upper["frames"]
                assert 0 <= record["met"] <= upper["met"] <= upper["frames"]
                assert sum(seen for _, seen in record["per_ue"]) == record["frames"]
                assert sum(met for met, _ in record["per_ue"]) == record["met"]
                assert 0 <= record["miss_prbs"] <= record["lc_prbs"]
                assert record["dropped"] + record["met"] <= record["frames"]
                assert record["downshifted_met"] <= record["downshifted"]
                checks["policy_oracle_pairs"] += 1
            assert row["O"]["met"] <= row["O_half"]["met"]
        for item in summary:
            key = tuple(item[field] for field in ("dataset", "app", "level",
                                                  "lc_ues", "weak_ues", "rank"))
            raw = raw_by_scenario.pop(key)
            assert len(raw) == item["seeds"]
            policies = item["policies"]
            rates = {}
            for p, result in policies.items():
                trials = [row["results"][p][0] if p in POLICIES else row[p] for row in raw]
                assert (result["met"], result["frames"]) == (
                    sum(row["met"] for row in trials), sum(row["frames"] for row in trials)
                )
                rates[p] = sum(x["met"] / x["frames"] for x in trials) / len(trials)
                assert abs(rates[p] * 100 - result["share_percent"]) < 1e-9
                assert "ci95_pp" not in result
                if p in POLICIES:
                    assert sum(met for met, _ in result["per_ue"]) == result["met"]
                    assert sum(total for _, total in result["per_ue"]) == result["frames"]
            best = max(POLICIES[:5], key=rates.__getitem__)
            assert item["best_baseline"] == best
            for p, result in policies.items():
                assert abs((rates[p] - rates[best]) * 100 - result["gap_pp"]) < 1e-9
                info = {key: item[key] for key in (
                    "dataset", "app", "level", "weak_ues", "rank", "seeds"
                )}
                out = dict(**info, delta_db=offset, policy=p, baseline=best, **result)
                if p in POLICIES:
                    out["per_ue"] = json.dumps(out["per_ue"], separators=(",", ":"))
                    out["miss_pct_cell_prb"] = percent(
                        out["miss_prbs"], out["lc_prbs"] + out["be_prbs"]
                    )
                    out["miss_pct_lc_prb"] = percent(out["miss_prbs"], out["lc_prbs"])
                output_rows.append(out)
                checks["summary_policy_rows"] += 1
        assert not raw_by_scenario

    nominal = [r for r in output_rows if r["rank"] == 1 and r["delta_db"] == 0]
    diagnostics = {}
    for dataset in sorted({r["dataset"] for r in nominal}):
        rows = [r for r in nominal if r["dataset"] == dataset]
        all_weak = [r for r in output_rows if r["dataset"] == dataset and r["weak_ues"] > 0]
        diagnostics[dataset] = {
            "nominal_max_weak_gain_pp": {p: max(r["gap_pp"] for r in rows if
                                              r["policy"] == p and r["weak_ues"] > 0)
                                          for p in ("P5", "P6", "O")},
            "all_sensitivity_max_weak_gain_pp": {p: max(r["gap_pp"] for r in all_weak
                                                       if r["policy"] == p)
                                                for p in ("P5", "P6", "O")},
            "nominal_P6": {q: sum(r[q] for r in rows if r["policy"] == "P6") for q in
                           ("frames", "downshifted", "downshifted_met", "saved_bytes")},
        }
    with (ROOT / "pilot_metrics.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(output_rows)
    audit = dict(checks=checks, all_good=all_good, diagnostics=diagnostics, worker_cpu_s=cpu)
    (ROOT / "audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()

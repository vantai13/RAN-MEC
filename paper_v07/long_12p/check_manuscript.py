"""Check the retained tables and the interval-service construction."""

import itertools
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_interval_service():
    blocks = ((0, 1), (2, 3))
    intervals = [(u, v) for u in range(4) for v in range(u + 1, 5)]
    checked = 0
    for caps in itertools.product(range(3), repeat=4):
        feasible_capacities = list(itertools.product(*(range(cap + 1) for cap in caps)))
        limits = [sum(caps[i] for i in block) for block in blocks]
        for floors in itertools.product(*(range(total + 1) for total in limits)):
            compatible = [s for s in feasible_capacities if all(
                sum(s[i] for i in block) >= floor for block, floor in zip(blocks, floors, strict=True))]
            for u, v in intervals:
                claimed = sum(max(0, floor - sum(caps[i] for i in block if not u <= i < v))
                              for block, floor in zip(blocks, floors, strict=True))
                realized_min = min(sum(s[u:v]) for s in compatible)
                assert claimed == realized_min, (caps, floors, u, v)
                checked += 1
    print(f"PASS block service formula on {checked:,} exhaustive capacity-cap/floor/interval combinations")


def check_tolerance_rank():
    n = 240
    denominator = 10 ** n
    w = [math.comb(n, k) * 9 ** k for k in range(n + 1)]
    # The exact alpha/2 tail is 1/40 when alpha for the confidence is 0.05.
    assert 40 * sum(w[226:]) <= denominator < 40 * sum(w[225:])
    print("PASS binomial tolerance rank 226 computed with exact integers")


def check_paper_tables():
    extended = json.loads((ROOT / "extended_numbers.json").read_text())
    manuscript = (ROOT / "sections/evaluation.tex").read_text()
    groups = {
        "Hybrid vs.\\ buckets, 2/4": "hybrid_vs_bucket_2_4",
        "Hybrid 2/4 vs.\\ hybrid 3/3": "hybrid_2_4_vs_3_3",
        "Buckets 2/4 vs.\\ buckets 3/3": "bucket_2_4_vs_3_3",
    }
    for label, key in groups.items():
        counts = extended["approved_pair_counts"][key]
        cells = " & ".join(str(counts[tag]) for tag in ("11", "10", "01", "00"))
        assert f"{label} & {cells}" in manuscript
    families = {"aligned": "Aligned changes", "oscillation": "Oscillation",
                "service_lag": "Lagged service", "short_burst": "Short burst"}
    for key, values in extended["family_safe_bucket_hybrid"].items():
        assert families[key] + " & " + " & ".join(map(str, values)) in manuscript
    labels = dict(zip(("goodput", "grant", "knn_simple", "knn_telemetry", "shadow_flat", "shadow_phase4",
                       "shadow_phase12", "shadow_adjusted"),
                      ("Recent payload goodput", "Recent MAC grants", "Scenario nearest neighbor",
                       "Telemetry nearest neighbor", "Flat probe profile", "Four-slot probe profile",
                       "Twelve-slot probe profile", "Four-slot with grant adjustment"), strict=True))
    for name, row in extended["epa_decisions"].items():
        text = f'{labels[name]} & $' + f'{row["true_approve"]}/{row["safe"]}$ & $'
        text += f'{row["false_approve"]}/{row["unsafe"]}$'
        assert text in manuscript, text
    assert "166 are certified" in manuscript and extended["both_compact_abstain_full_approves"] == 166
    assert "symmetric split bounds misses by 24" in manuscript and "bounds them by three" in manuscript
    print("PASS paired, workload-family and eight-method LTE tables against recounted values")


if __name__ == "__main__":
    check_interval_service()
    check_tolerance_rank()
    check_paper_tables()

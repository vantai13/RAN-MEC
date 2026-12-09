"""Generate raw per-UE records on the VM, using paired seeds across arms."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import csv
from itertools import product
from pathlib import Path
from time import monotonic

from premise import CONFIG, ctho, link_rate, oracle, reactive, sample, score, simulate

ARMS = ("P0", "P1", "P2", "P3", "P3b", "ctHO", "P3_true", "P3b_true", "OR")


def run_cell(cell):
    k, gbps, model_name, predictor = cell
    model = CONFIG["models"][model_name]
    rate = link_rate(gbps, model)
    base_itl = 1000 / model["decode_tps"]
    rows = []
    for seed in range(CONFIG["seeds"]):
        users = sample(k, predictor, seed)
        itl = [base_itl] * k
        detour_itl = [base_itl + user.detour_ms for user in users]
        runs = {
            "P0": ((0.0, 0.0, 0.0),) * k,
            "P1": reactive(users, model, rate),
            "ctHO": ctho(users, model, rate),
        }
        for arm in ("P2", "P3", "P3b"):
            runs[arm] = simulate(users, model, rate, arm)
        for arm in ("P3", "P3b"):
            runs[arm + "_true"] = simulate(users, model, rate, arm, True)
        candidates = [value for arm, value in runs.items() if arm != "P0"]
        runs["OR"], examined, floor = oracle(users, model, rate, itl, candidates)
        or_hits, or_worst = score(runs["OR"], itl)
        for candidate in candidates:
            hits, worst = score(candidate, itl)
            assert hits < or_hits or (hits == or_hits and or_worst <= worst + 1e-7)
        for arm in ARMS:
            gaps = detour_itl if arm == "P0" else itl
            for i, (user, (sit, wasted, sent), gap) in enumerate(zip(users, runs[arm], gaps)):
                assert sit >= 0 and wasted >= 0 and sent >= 0
                rows.append({
                    "k": k, "gbps": gbps, "model": model_name, "prediction_m": predictor,
                    "seed": seed, "ue": i, "arm": arm, "handover_s": user.handover,
                    "context_tokens": user.context, "first_estimate_s": user.estimate,
                    "revision_s": user.revision, "revised_estimate_s": user.revised_estimate,
                    "initial_wrong_target": int(user.wrong), "detour_added_ms": user.detour_ms,
                    "sit_ms": sit * 1000, "itl_ms": gap, "itl_penalty_ms": gap - base_itl,
                    "met": int(sit * 1000 <= CONFIG["sit_slo_ms"] + 1e-8 and
                               gap <= CONFIG["itl_slo_ms"]),
                    "wasted_bytes": wasted * model["kv_bytes"],
                    "useful_kv_bytes": sent * model["kv_bytes"],
                    "oracle_examined": examined if arm == "OR" else 0,
                    "oracle_floor": int(floor) if arm == "OR" else 0,
                })
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=8, choices=range(1, 11))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    rates = sorted(set(CONFIG["sourced_gbps"]) | set(CONFIG["objection_gbps"]))
    cells = list(product(CONFIG["K"], rates, CONFIG["models"], CONFIG["predictor"]))
    if args.smoke:
        cells = [(4, .1, "Qwen3-14B", "50"), (8, .1, "Qwen3-14B", "50")]
    start = monotonic()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        with (args.output / "raw.csv").open("w", newline="") as output:
            writer = None
            for j, rows in enumerate(pool.map(run_cell, cells), 1):
                if writer is None:
                    writer = csv.DictWriter(output, fieldnames=tuple(rows[0]))
                    writer.writeheader()
                writer.writerows(rows)
                output.flush()
                if j % 24 == 0 or j == len(cells):
                    print(f"{j}/{len(cells)} cells at {monotonic() - start:.3f} s", flush=True)


if __name__ == "__main__":
    main()

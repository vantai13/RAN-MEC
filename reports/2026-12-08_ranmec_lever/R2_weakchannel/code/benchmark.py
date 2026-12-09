"""Time full-grid and O/O_half costs at the larger LC population."""
import itertools
import json
from pathlib import Path

from experiment import CONFIG, DATA, FULL_HISTORY, HISTORY, inputs, replay_bundle, traces

import numpy as np


def main():
    n = max(CONFIG["lc_ues"])
    weak_count = max(CONFIG["weak_ues"][str(n)])
    rows = []
    for dataset in CONFIG["dataset_names"]:
        pool = traces(dataset, DATA)
        good = pool[False]
        weak = pool[True]
        if not good or not weak:
            raise ValueError(f"Benchmark requires both trace strata: {dataset}")
        proc, dl = inputs()["SS", "stress"]
        for index, seed in enumerate(CONFIG["seeds"]["pilot"]):
            channels = []
            for number, stratum in ((n - weak_count, good), (weak_count, weak)):
                chosen = itertools.islice(itertools.cycle(stratum), index, number + index)
                for label, mcs in chosen:
                    padded = np.pad(mcs, (FULL_HISTORY - HISTORY, 0), mode="edge")
                    channels.append((label, padded))
            tune = replay_bundle(dataset, ("SS", "stress", n, weak_count), seed,
                                 channels, proc, dl, 1, CONFIG["grid"], False)
            chosen = {policy: options[0] for policy, options in CONFIG["grid"].items()}
            run = replay_bundle(dataset, ("SS", "stress", n, weak_count), seed,
                                channels, proc, dl, 1, chosen, True)
            rows.append(dict(dataset=dataset, seed=seed, tune_cpu_s=tune["cpu_s"],
                             eval_cpu_s=run["cpu_s"], oracle=run["O"]["method"],
                             downshift_oracle=run["O_half"]["method"]))
    scenarios = len(CONFIG["dataset_names"]) * len(CONFIG["apps"]) * 2 * sum(
        len(grid) for grid in CONFIG["weak_ues"].values()
    )
    projection = (
        max(row["tune_cpu_s"] for row in rows) * len(CONFIG["seeds"]["tune"]) +
        max(row["eval_cpu_s"] for row in rows) * CONFIG["seeds"]["full_count"]
    ) * scenarios
    workers = 4
    utilization = 0.9
    report = dict(benchmark_only=True, trace_condition="reused/padded for compute only",
                  scenarios=scenarios, projected_full_nominal_cpu_s=projection,
                  planning_workers=workers, assumed_utilization=utilization,
                  projected_worker_wall_s=projection / (workers * utilization), runs=rows)
    Path("results/compute_projection.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

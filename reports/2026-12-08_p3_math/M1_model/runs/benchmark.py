"""Benchmark the oracle and the full NR policy panel without running E3."""

import argparse
from pathlib import Path
from time import perf_counter, process_time

from p3m.config import ROOT, e3_values, old_scenario
from p3m.oracle import solve
from p3m.sim import Episode
from runs.experiments import cells, run_episode, write_json


def measure(function, *args, **kwargs):
    wall, cpu = perf_counter(), process_time()
    result = function(*args, **kwargs)
    return result, {"wall_seconds": perf_counter() - wall, "cpu_seconds": process_time() - cpu}


def benchmark(folder=ROOT / "results"):
    scenario = old_scenario(3)
    ep = Episode.build(scenario, 8000)
    pending, done = ep.oracle_inputs()
    bound, oracle = measure(solve, pending, scenario.radio, ep.trace,
                            scenario.t0, scenario.stop)
    oracle.update(mode=bound.mode, bound=bound.bound + done, edges=bound.edges,
                  lte_rate_packets_per_ms=3, seed=8000)
    pilots = []
    for environment, gen, comp, load in (("umi", "G1", 1, 0.5), ("umi", "G2", 4, 1.2),
                                         ("uma", "G3", 4, 1.2), ("uma", "G4", 2, 0.9)):
        job = dict(experiment="E3", gen=gen, comp=comp, load=load, environment=environment,
                   seed=18000, split="test")
        rows, tick = measure(run_episode, job)
        tick.update(job, policy_episodes=len(rows), oracle_mode=rows[0]["oracle_mode"],
                    oracle_edges=rows[0]["oracle_edges"], cell_offered=rows[0]["cell_offered"],
                    target_load_attainable=rows[0]["target_load_attainable"],
                    oracle_violations=sum(r["oracle_violation"] for r in rows))
        pilots.append(tick)
        print(tick, flush=True)
    scenarios = sum(1 for _ in cells("E3"))
    times = [p["cpu_seconds"] for p in pilots]
    low, central, high = (value * scenarios for value in (min(times), sum(times) / len(times), max(times)))
    efficiency = 0.9
    workers = 12
    values, sources = e3_values()
    report = dict(oracle=oracle, full_scenarios=pilots, projected_e3_scenarios=scenarios,
                  projected_cpu_seconds=[low, central, high], cloud_workers=workers,
                  parallel_efficiency_assumption=efficiency,
                  projected_cloud_seconds=central / (workers * efficiency),
                  projected_local_four_worker_seconds=central / (4 * efficiency),
                  complete_e3_run=False, e3_values=values, e3_sources=sources)
    write_json(folder / "benchmark.json", report)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--folder", type=Path, default=ROOT / "results")
    benchmark(parser.parse_args().folder)

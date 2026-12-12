"""D3c target design. The load pair is defined on the near/high arm."""
import argparse
import csv
import hashlib
from dataclasses import asdict, replace

import numpy as np

from design import ROOT, coefficients, model, sample_designs, sizes, table
from run import traces

AXIS = range(30, 131, 10)
FINE = range(90, 111, 2)
TOL = .01
BASE_IDS = ("S0468", "S0906")


def targets():
    for letter, base_id in zip(("A", "G"), BASE_IDS):
        for radio in AXIS:
            for gpu in AXIS:
                yield f"{letter}{radio:03d}{gpu:03d}", "grid", base_id, radio, gpu
        for point in FINE:
            yield f"{letter}R{point:03d}", "radio_line", base_id, point, 60
            yield f"{letter}U{point:03d}", "gpu_line", base_id, 60, point


def make_designs():
    source = {d.id: d for d in sample_designs()}
    result = {}
    for cell, panel, source_id, radio_pct, gpu_pct in targets():
        base = source[source_id]
        cap, _ = coefficients(base)
        radio_floor = float(max(np.asarray(sizes(base, True)) * base.fps / (.9 * cap)))
        service_s = float(traces()[base.stress].mean()) / 1e6
        gpu_floor = base.fps * service_s
        radio, gpu = radio_pct / 100, gpu_pct / 100
        need_bg = .9 * (radio - radio_floor)
        need_jobs = gpu / service_s - base.fps
        d = replace(base, id=cell, panel=panel, bg=max(0., need_bg), gpu_bg=max(0., need_jobs))
        m = model(d, True, False, traces())
        problems = []
        if abs(m["rho_radio"] - radio) > TOL + 1e-12:
            problems.append("radio_below_floor")
        if abs(m["rho_gpu"] - gpu) > TOL + 1e-12:
            problems.append("gpu_below_floor")
        if d.gpu_bg > 60:
            problems.append("gpu_above_60_jobs_per_s")
        result[cell] = (d, dict(source_id=source_id, radio_target=radio, gpu_target=gpu,
                               radio_floor=radio_floor, gpu_floor=gpu_floor,
                               bg_required_fraction=need_bg, gpu_required_job_s=need_jobs,
                               bg_ul_B_s=d.bg * cap[0], bg_dl_B_s=d.bg * cap[1],
                               rho_radio_near_high=m["rho_radio"], rho_gpu_near_high=m["rho_gpu"],
                               outside_D3_bg_range=int(d.bg > .5), feasible=int(not problems),
                               reason="|".join(problems)))
    for low, high in ((30, 45), (45, 60)):
        base = next(d for d in source.values()
                    if d.app == "XR" and d.offered_high and (d.low_mbps, d.high_mbps) == (low, high))
        cell = "X" + base.id[1:]
        d = replace(base, id=cell, panel="xr_dl")
        result[cell] = (d, dict(source_id=base.id, feasible=1, reason=""))
    return result


def session_seeds(cell):
    seed = int.from_bytes(hashlib.sha256(f"grid_cov:{cell}".encode("ascii")).digest()[:16], "big")
    rng = np.random.Generator(np.random.PCG64(seed))
    while True:
        yield int(rng.integers(0, 2**63, dtype=np.uint64))


def workload(d):
    groups = len(table(d.prbs, d.tdd)[0])
    return d.scs_khz * d.n_ue * (1 + d.bg) * (1 + groups / 16) * (1 + d.fps / 60)


def write_rows(path, rows):
    rows = list(rows)
    fields = dict.fromkeys(key for row in rows for key in row)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(fields))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=ROOT / "results")
    args = parser.parse_args()
    from pathlib import Path
    output = Path(args.output)
    designs = make_designs()
    write_rows(output / "design_cov.csv", (asdict(d) | facts for d, facts in designs.values()))
    grid = [(d, facts) for d, facts in designs.values() if facts["feasible"] and d.app != "XR"]
    heaviest = sorted(grid, key=lambda pair: (-workload(pair[0]), pair[0].id))[:5]
    (output / "pilot_ids.txt").write_text("".join(f"{d.id}\n" for d, _ in heaviest))
    print(f"{len(designs)} IDs, {sum(f['feasible'] for _, f in designs.values())} feasible, "
          f"{sum(f['feasible'] and not f.get('outside_D3_bg_range', 0) for _, f in designs.values())} "
          "feasible within prior background range (including XR)")


if __name__ == "__main__":
    main()

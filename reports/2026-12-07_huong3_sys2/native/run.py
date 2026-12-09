"""Generate locked SYS2 LTE data. The cal, test, and shifted splits use disjoint runs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import itertools
import json
import os
from pathlib import Path
import random
import subprocess
from time import perf_counter

ROOT = Path(__file__).resolve().parent
SYS2 = ROOT.parent
NS3 = Path(os.environ.get("NS3_DIR", "/home/vantai/research/simulators/ns-3-dev"))
FAD = {"epa": "fading_trace_EPA_3kmph.fad", "eva": "fading_trace_EVA_60kmph.fad"}
CONFIG = json.loads((ROOT / "config.json").read_text())
COORD_NAMES = ("distance", "rate", "background", "prefill")


def digest(path):
    with path.open("rb") as raw:
        return hashlib.file_digest(raw, "sha256").hexdigest()


def scenarios(split):
    if split in {"e1", "e2"}:
        root = CONFIG[split]
        dims = [root[f"{s}s"] for s in COORD_NAMES] + [root["reps"]]
        for i, (distance, rate, background, prefill, rep) in enumerate(itertools.product(*dims)):
            if split == "e1":
                comparators = itertools.product(CONFIG["treatments"], ("reserved50",))
            else:
                comparators = itertools.product(("control", "d_all"), CONFIG["topologies"])
            for treatment, topology in comparators:
                fade, error, harq = CONFIG["treatments"][treatment]
                yield dict(id=i, treatment=treatment, topology=topology, distance=distance,
                           rate=rate, background=background, prefill=prefill, replicate=rep,
                           fading=fade, phy_errors=error, harq=harq,
                           ns3_seed=742201, ns3_run=root["first_run"] + i)
    else:
        root = CONFIG["sampler"]
        regime = root[split]
        chooser = random.Random(regime["draw_seed"])
        key_distance = "shift_distances" if split == "shift" else "distances"
        for i in range(regime["cases"]):
            choices = [chooser.choice(root[key]) for key in (key_distance, "rates", "backgrounds", "prefills")]
            yield dict(id=i, treatment="d_shift" if split == "shift" else "d_all",
                       topology="reserved50", **dict(zip(COORD_NAMES, choices, strict=True)),
                       fading="eva" if split == "shift" else "epa", phy_errors=True, harq=True,
                       ns3_seed=root["rng_seed_ns3"], ns3_run=regime["first_run"] + i,
                       draw_seed=regime["draw_seed"])


def execute(split, workers, repair):
    subprocess.run(["sha256sum", "-c", "source.sha256"], cwd=ROOT, check=True)
    subprocess.run(["sha256sum", "-c", "inputs.sha256"], cwd=ROOT, check=True)
    if split in {"heldout", "shift"}:
        # This receipt is created by the coordinating agent after locking calibration/scoring.
        subprocess.run(["sha256sum", "-c", "truth_release.sha256"], cwd=SYS2, check=True)
    raw = ROOT / split
    raw.mkdir(exist_ok=False)
    tasks = [dict(row, split=split) for row in scenarios(split)]
    prior = {}
    if repair:
        if split not in {"e1", "e2"}:
            raise ValueError("Technical repair is restricted to development.")
        attempted = ROOT / repair
        subprocess.run(["sha256sum", "-c", "manifest.sha256"], cwd=attempted, check=True)
        for row in json.loads((attempted / "manifest.json").read_text()):
            for field in ("path", "stderr"):
                row[field] = str(Path(repair) / Path(row[field]).name)
            assert digest(ROOT / row["path"]) == row["sha256"]
            assert digest(ROOT / row["stderr"]) == row["stderr_sha256"]
            prior[row["id"], row["treatment"], row["topology"]] = row

    def capture(row):
        old = prior.get((row["id"], row["treatment"], row["topology"]))
        if old:
            for key, value in row.items():
                assert old[key] == value
            startup_failure = old["return_code"] == 1 and (ROOT / old["stderr"]).read_text().startswith(
                "Invalid command-line argument: --fading")
            if not startup_failure:
                return dict(old, copied_manifest_record_from=repair)
        name = f"{row['id']:03d}_{row['treatment']}_{row['topology']}"
        path, stderr = raw / f"{name}.csv", raw / f"{name}.stderr"
        shared, bandwidth, total = CONFIG["topologies"][row["topology"]]
        fading = NS3 / "src/lte/model/fading-traces" / FAD[row["fading"]] if row["fading"] != "none" else ""
        options = [f"--distance={row['distance']}", f"--rate={row['rate']}", f"--background={row['background']}",
                   f"--prefill={row['prefill']}", f"--shared={int(shared)}", f"--bandwidth={bandwidth}",
                   f"--phyErrors={int(row['phy_errors'])}", f"--harq={int(row['harq'])}",
                   "--scheduler=rr", f"--run={row['ns3_run']}", f"--rngSeed={row['ns3_seed']}"]
        if fading:
            options.append(f"--fading={fading}")
        with path.open("xb") as out, stderr.open("xb") as err:
            result = subprocess.run([str(ROOT / "native"), *options], stdout=out, stderr=err, check=False)
        with path.open() as file:
            count = sum(1 for _ in csv.DictReader(file))
        return dict(row, bandwidth=bandwidth, total_prb=total, stop_ms=CONFIG["simulator"]["stop_ms"],
                    rlc_sdu_bytes=CONFIG["simulator"]["sdu_bytes"], scheduler="rr",
                    native_opportunities=list(range(321, 389)),
                    plan_eligible=[320,368], topology_shared=shared,
                    fading_file=FAD.get(row["fading"]), path=str(path.relative_to(ROOT)), rows=count,
                    sha256=digest(path), stderr=str(stderr.relative_to(ROOT)), stderr_sha256=digest(stderr),
                    return_code=result.returncode)

    start = perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        report = list(pool.map(capture, tasks))
    manifest = raw / "manifest.json"
    with manifest.open("x") as file:
        json.dump(report, file, indent=2)
        file.write("\n")
    with (raw / "manifest.sha256").open("x") as sig:
        sig.write(f"{digest(manifest)}  {manifest.name}\n")
    print(f"{split}: {len(report)} cases, {sum(not r['return_code'] for r in report)} processes complete, "
          f"{sum(r['rows'] for r in report)} events, wall {perf_counter()-start:.2f} s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=("e1", "e2", "cal", "heldout", "shift"))
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--repair", help="Archived development directory with startup failures")
    args = parser.parse_args()
    execute(args.split, args.workers, args.repair)

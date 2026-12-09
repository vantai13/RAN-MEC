"""Run locked native LTE scenarios without reading outcomes."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
NS3 = Path(os.environ.get("NS3_DIR", "/home/vantai/research/simulators/ns-3-dev"))


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main():
    subprocess.run(["sha256sum", "-c", "experiment.sha256"], cwd=ROOT, check=True)
    c = json.loads((ROOT / "config.json").read_text())
    raw = ROOT / "raw"
    raw.mkdir(exist_ok=False)
    dimensions = [c[k] for k in ("rates", "competition", "nominal_distances_m", "replicates")]
    tasks = [(i, mode, rate, background, d, rep) for i, (rate, background, d, rep)
             in enumerate(itertools.product(*dimensions)) for mode in c["modes"]]

    def capture(task):
        i, mode, rate, background, d, rep = task
        run = c["base_rng_run"] + i
        distance = d + (c["stress_add_distance_m"] if mode == "stress" else 0)
        csv_path = raw / f"{i:03d}_{mode}.csv"
        stderr_path = csv_path.with_suffix(".stderr")
        options = [f"--mode={mode}", "--scheduler=rr", f"--rate={rate}", f"--background={background}",
                   f"--distance={distance}", f"--run={run}", "--tap=1", "--probe=0"]
        if mode == "stress":
            options.append(f"--fading={NS3 / 'src/lte/model/fading-traces/fading_trace_EPA_3kmph.fad'}")
        with csv_path.open("xb") as out, stderr_path.open("xb") as err:
            result = subprocess.run([str(ROOT / "reserved"), *options], stdout=out, stderr=err, check=False)
        with csv_path.open() as file:
            number = sum(1 for _ in csv.DictReader(file))
        return dict(id=i, mode=mode, rate=rate, background=background, distance=distance, rep=rep,
                    rng_run=run, path=str(csv_path.relative_to(ROOT)), sha256=sha(csv_path),
                    rows=number, return_code=result.returncode)

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(capture, tasks))
    with (ROOT / "manifest.json").open("x") as file:
        json.dump(results, file, indent=2)
        file.write("\n")
    print("cases:", len(results), "processes passed:", sum(r["return_code"] == 0 for r in results),
          "events:", sum(r["rows"] for r in results))


if __name__ == "__main__":
    main()

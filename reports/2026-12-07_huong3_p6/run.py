"""Generate native ns-3 LTE queue-instrumentation traces."""
import csv
import hashlib
import itertools
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
NS3 = Path(os.environ.get("NS3_DIR", "/home/vantai/research/simulators/ns-3-dev"))


def sha(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def run():
    subprocess.run(["sha256sum", "-c", "source.sha256"], cwd=ROOT, check=True)
    subprocess.run(["sha256sum", "-c", "inputs.sha256"], cwd=ROOT, check=True)
    config = json.loads((ROOT / "config.json").read_text())
    fading = NS3 / "src/lte/model/fading-traces" / config["fading"]
    raw = ROOT / "raw"
    raw.mkdir(exist_ok=False)
    coordinates = itertools.product(*(config[key] for key in (
        "schedulers", "distances_m", "rates", "competition", "repetitions")))
    tasks = []
    for index, (sched, distance, rate, competition, rep) in enumerate(coordinates):
        q = dict(id=index, scheduler=sched, distance=distance, rate=rate,
                 background=competition, run=config["first_run"] + index, rep=rep)
        tasks.extend([dict(q, probe=0, tap=1, mode="regular"), dict(q, probe=1, tap=1, mode="probe")])
        if index in config["bypass_ids"]:
            tasks.append(dict(q, probe=0, tap=0, mode="bypass"))

    def capture(row):
        name = f"{row['id']:02d}_{row['mode']}"
        csv_path, stderr = raw / f"{name}.csv", raw / f"{name}.stderr"
        arguments = [f"--{key}={row[key]}" for key in ("scheduler", "distance", "rate", "background",
                                                      "run", "probe", "tap")]
        with csv_path.open("xb") as out, stderr.open("xb") as err:
            subprocess.run([str(ROOT / "queue_audit"), *arguments, f"--fading={fading}"],
                           stdout=out, stderr=err, check=True)
        with csv_path.open() as file:
            reader = csv.DictReader(file)
            count = sum(1 for _ in reader)
        return dict(row, csv=str(csv_path.relative_to(ROOT)), rows=count, sha256=sha(csv_path))

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(capture, tasks))
    with (ROOT / "manifest.json").open("x") as file:
        json.dump(results, file, indent=2)
        file.write("\n")
    print(f"completed {len(results)} processes, {sum(r['rows'] for r in results)} collected events")


if __name__ == "__main__":
    run()

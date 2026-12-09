"""Capture raw ns-3 events for disjoint discovery, calibration, and validation splits."""

import argparse
import concurrent.futures
import gzip
import hashlib
import itertools
import json
import random
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
NS3 = Path("/home/vantai/research/simulators/ns-3-dev")
FADING = NS3 / "src/lte/model/fading-traces"
FAD = {"epa": "fading_trace_EPA_3kmph.fad", "eva": "fading_trace_EVA_60kmph.fad"}
LEVELS = (("rr", "pf"), (0, 1), (120, 360, 650), (1, 2, 3, 4))
SPLITS = ("dev_probe", "dev", "cal_probe", "cal", "test_probe", "test", "stress", "stress_probe")


def sha(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def matrix(split):
    idx = SPLITS.index(split)
    is_probe = split.endswith("_probe")
    rng = random.Random(712202600 + idx)
    if split == "dev_probe":
        combos = [(s, b, d, 1) for s, b, d, r in itertools.product(*LEVELS[:3], range(6))]
    elif split == "dev":
        combos = [x[:4] for x in itertools.product(*LEVELS, range(2))]
    else:
        dists = (150, 490, 730) if split.startswith("stress") else LEVELS[2]
        n = {"cal_probe": 96, "cal": 192, "test_probe": 96, "test": 240, "stress": 96, "stress_probe": 60}[split]
        combos = [(rng.choice(LEVELS[0]), rng.choice(LEVELS[1]), rng.choice(dists),
                   1 if is_probe else rng.choice(LEVELS[3])) for _ in range(n)]
    return [
        {"id": i, "scheduler": s, "background": b, "distance": d, "rate": r,
         "probe": is_probe, "channel": "eva" if split.startswith("stress") else "epa",
         "run": 100000 + idx * 1000 + i}
        for i, (s, b, d, r) in enumerate(combos)
    ]


def run(config):
    command = [
        str(ROOT / "lte_cutover"), *[f"--{k}={config[k]}" for k in ("scheduler", "background", "distance", "rate", "run")],
        f"--fading={FADING / FAD[config['channel']]}", f"--probe={int(config['probe'])}",
    ]
    result = subprocess.run(command, capture_output=True, text=True, timeout=25)
    if result.returncode or result.stderr.strip() or not result.stdout.startswith("kind,t_ns,seq,site,rnti,bytes\n"):
        raise RuntimeError((config, result.returncode, result.stderr[:2000], result.stdout[:120]))
    events = [[kind, int(t), int(seq), int(site), int(rnti), int(count)]
              for kind, t, seq, site, rnti, count in (line.split(",") for line in result.stdout.splitlines()[1:])]
    if not events or not any(e[0] == "mac" for e in events):
        raise ValueError(f"No radio grants for {config}")
    return {"case": config, "events": events}


def capture(split, workers):
    if split not in {"dev", "dev_probe"}:
        checksums = json.loads((ROOT / "design.lock.json").read_text())
        for name, checksum in checksums.items():
            if sha(ROOT / name) != checksum:
                raise ValueError(f"Lock mismatch {name}")
        if split in {"test", "test_probe", "stress", "stress_probe"}:
            rule = json.loads((ROOT / "calibration_receipt.json").read_text())
            for name, checksum in rule.items():
                if sha(ROOT / name) != checksum:
                    raise ValueError(f"Calibration changed {name}")
    destination = ROOT / f"{split}.jsonl.gz"
    panel = matrix(split)
    with destination.open("xb") as bundle, gzip.GzipFile(fileobj=bundle, mode="wb", mtime=0) as stream:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            for i, entry in enumerate(pool.map(run, panel), 1):
                stream.write((json.dumps(entry, separators=(",", ":")) + "\n").encode())
                if i % 24 == 0:
                    print(f"{split}: {i}/{len(panel)}", flush=True)
    checksum = sha(destination)
    (ROOT / f"{split}.sha256").write_text(f"{checksum}  {destination.name}\n", encoding="ascii")
    print(f"{split}: {len(panel)} complete; {checksum}")


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("split", choices=SPLITS)
    args.add_argument("--workers", type=int, default=8)
    p = args.parse_args()
    capture(p.split, p.workers)

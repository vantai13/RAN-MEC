"""Recreate the old calibration outcomes with passive, sidecar-only UE telemetry."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import file_digest
import json
import math
import os
from pathlib import Path
import subprocess
from time import perf_counter

ROOT = Path(__file__).resolve().parent
SYS2 = ROOT.parents[2] / "2026-12-07_huong3_sys2"
NATIVE = SYS2 / "native"
NS3 = Path(os.environ.get("NS3_DIR", "/home/vantai/research/simulators/ns-3-dev"))


def sha256(path):
    with path.open("rb") as handle:
        return file_digest(handle,"sha256").hexdigest()


def execute(row, out):
    sid = row["id"]
    prefix = out / f"{sid:03d}"
    telemetry = prefix.with_suffix(".telemetry.csv")
    assert not telemetry.exists()
    old_stdout = NATIVE / row["path"]
    assert sha256(old_stdout) == row["sha256"]
    assert row["split"] == "cal" and row["fading"] == "epa" and row["bandwidth"] == 25
    trace = NS3 / "src/lte/model/fading-traces" / row["fading_file"]
    stdout, stderr = prefix.with_suffix(".stdout.csv"), prefix.with_suffix(".stderr.log")
    cmd = [str(ROOT/"native"),f"--distance={row['distance']}",f"--rate={row['rate']}",
           f"--background={row['background']}",f"--prefill={row['prefill']}",
           f"--shared={int(row['topology_shared'])}",f"--bandwidth={row['bandwidth']}",
           f"--phyErrors={int(row['phy_errors'])}",f"--harq={int(row['harq'])}",
           f"--scheduler={row['scheduler']}",f"--run={row['ns3_run']}",
           f"--rngSeed={row['ns3_seed']}",f"--fading={trace}",f"--ueMetricsPath={telemetry}"]
    with stdout.open("xb") as capture, stderr.open("xb") as errors:
        process = subprocess.run(cmd,stdout=capture,stderr=errors,check=False,timeout=90)
    actual = sha256(stdout)
    if process.returncode != 0 or actual != row["sha256"]:
        raise RuntimeError(f"Native replay failed or stdout changed for case {sid}")
    with telemetry.open(newline="") as stream:
        tele = list(csv.DictReader(stream))
    assert len(tele) >= 4
    assert all(230_000_000 <= int(r["t_ns"]) <= 310_000_000 for r in tele)
    assert len({r["rnti"] for r in tele}) == 1 and all(r["carrier"] == "0" for r in tele)
    assert all(math.isfinite(float(r[field])) and float(r[field]) > 0
               for r in tele for field in ("rsrp_w","sinr_linear"))
    return {"id":sid,"ns3_run":row["ns3_run"],"command":cmd,
            "stdout_verified": actual == row["sha256"], "original_stdout_sha256":row["sha256"],
            "stdout_sha256":actual,"telemetry":telemetry.name,"telemetry_sha256":sha256(telemetry),
            "rows":len(tele),"first_ns":int(tele[0]["t_ns"]),"last_ns":int(tele[-1]["t_ns"]),
            "stderr_sha256":sha256(stderr)}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--limit",type=int,default=240)
    cli.add_argument("--workers",type=int,default=6)
    cli.add_argument("--output",type=Path,required=True)
    args = cli.parse_args()
    assert 1 <= args.limit <= 240
    subprocess.run(["sha256sum","-c","capture_source.sha256"],cwd=ROOT,check=True)
    subprocess.run(["sha256sum","-c","manifest.sha256"],cwd=NATIVE / "cal",check=True)
    manifest = json.loads((NATIVE / "cal/manifest.json").read_text())[:args.limit]
    out = args.output.resolve()
    out.mkdir()
    begin = perf_counter()
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        receipt = list(executor.map(lambda row: execute(row,out),manifest))
    with (out/"manifest.json").open("x") as handle:
        json.dump(receipt,handle,indent=2)
        handle.write("\n")
    print(f"{len(receipt)} byte-matched episodes, {sum(r['rows'] for r in receipt)} telemetry rows, {perf_counter()-begin:.3f}s")

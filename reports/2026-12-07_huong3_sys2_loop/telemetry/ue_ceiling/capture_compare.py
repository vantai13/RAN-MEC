"""Byte-for-byte compare a read-only telemetry replay to an existing native panel."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
import math
from pathlib import Path
import subprocess
from time import perf_counter

from capture import NS3, ROOT, sha256


def replay(row, out, baseline):
    run_id = row["id"]
    prefix = out / f"{run_id:03d}"
    sidecar = prefix.with_suffix(".telemetry.csv")
    new_stdout = prefix.with_suffix(".stdout.csv")
    new_stderr = prefix.with_suffix(".stderr.log")
    assert not sidecar.exists()
    native = baseline/row["path"]
    assert sha256(native)==row["sha256"]
    assert row["bandwidth"] == 25 and row["scheduler"] == "rr"
    trace = NS3/"src/lte/model/fading-traces"/row["fading_file"]
    args = [str(ROOT/"native"),f"--distance={row['distance']}",f"--rate={row['rate']}",
            f"--background={row['background']}",f"--prefill={row['prefill']}",
            f"--shared={int(row['topology_shared'])}",f"--bandwidth={row['bandwidth']}",
            f"--phyErrors={int(row['phy_errors'])}",f"--harq={int(row['harq'])}",
            f"--scheduler={row['scheduler']}",f"--run={row['ns3_run']}",f"--rngSeed={row['ns3_seed']}",
            f"--fading={trace}",f"--ueMetricsPath={sidecar}"]
    with new_stdout.open("xb") as payload,new_stderr.open("xb") as diagnostic:
        res = subprocess.run(args,stdout=payload,stderr=diagnostic,check=False,timeout=90)
    actual = sha256(new_stdout)
    if res.returncode or actual != row["sha256"]:
        raise RuntimeError(f"Native replay failed or stdout changed for {row['split']}/{run_id}")
    with sidecar.open(newline="") as inp:
        tele = list(csv.DictReader(inp))
    times = [int(r["t_ns"]) for r in tele]
    assert len(tele) >= 4 and min(times) >= 230_000_000 and max(times) <= 310_000_000
    assert all(b-a == 1_000_000 for a,b in zip(times,times[1:]))
    assert len({r["rnti"] for r in tele}) == 1 and all(r["carrier"] == "0" for r in tele)
    assert all(math.isfinite(float(r[field])) and float(r[field]) > 0
               for r in tele for field in ("rsrp_w","sinr_linear"))
    return {"id":run_id,"ns3_run":row["ns3_run"],"command":args,
            "offered_rate":row["rate"],"stdout_verified":actual==row["sha256"],
            "original_stdout_sha256":row["sha256"],"stdout_sha256":actual,
            "telemetry":sidecar.name,"telemetry_sha256":sha256(sidecar),"rows":len(tele),
            "first_ns":times[0],"last_ns":times[-1],"samples_at_or_after_290ms":sum(t>=290_000_000 for t in times),
            "stderr_sha256":sha256(new_stderr)}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--native",type=Path,required=True)
    cli.add_argument("--panel",choices=("heldout","truth2","shift2"),required=True)
    cli.add_argument("--output",type=Path,required=True)
    cli.add_argument("--workers",type=int,default=6)
    args = cli.parse_args()
    subprocess.run(["sha256sum","-c","transfer_source.sha256"],cwd=ROOT,check=True)
    if args.panel != "heldout":
        subprocess.run(["sha256sum","-c",f"{args.panel}_release.sha256"],cwd=ROOT,check=True)
    panel = args.native/args.panel
    subprocess.run(["sha256sum","-c","manifest.sha256"],cwd=panel,check=True)
    rows = json.loads((panel/"manifest.json").read_text())
    assert len(rows) == (120 if args.panel == "shift2" else 240)
    assert all(row["split"] == args.panel and row["fading"]==("eva" if args.panel=="shift2" else "epa")
               for row in rows)
    if args.panel != "heldout":
        first_id = 742000 if args.panel == "shift2" else 741000
        assert [r["ns3_run"] for r in rows] == list(range(first_id,first_id+len(rows)))
    target = args.output.resolve()
    target.mkdir()
    begin = perf_counter()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        receipt = list(workers.map(lambda row: replay(row,target,args.native),rows))
    with (target/"manifest.json").open("x") as handle:
        json.dump(receipt,handle,indent=2)
        handle.write("\n")
    print(f"{args.panel}: {len(receipt)} byte-matched episodes, {sum(r['rows'] for r in receipt)} UE reports, {perf_counter()-begin:.3f}s")


if __name__ == "__main__":
    main()

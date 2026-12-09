"""Reproduce the SMEC lever audit from the pinned archive and local paper."""
from dataclasses import replace
from hashlib import sha256
import platform
from time import perf_counter

import numpy as np
import pymupdf

from headroom import score_headroom
from inventory import write_inventory
from measurements import DATA, OUT, SETTINGS, busy_pipeline_sensitivity, decompose, read_conditions
from measurements import read_log, verify_archive, write_csv
from schedulers import extract_schedulers, score_scheduler_choices


def main():
    start = perf_counter()
    print(f"Python {platform.python_version()}, NumPy {np.__version__}, PyMuPDF {pymupdf.VersionBind}")
    for path in (DATA / f'{SETTINGS["commit"]}.tar.gz', OUT / "code/settings.json"):
        print(f"SHA256 {sha256(path.read_bytes()).hexdigest()}  {path}")
    tree, blobs = verify_archive()
    logs = [read_log(DATA / blob["path"]) for blob in blobs if blob["path"].startswith("measurements/")]
    write_inventory(tree, blobs, logs)
    conditions = read_conditions(logs)
    decomposition = decompose(conditions)
    pipeline = busy_pipeline_sensitivity(logs, conditions)
    print(f"PASS decomposition: {len(decomposition)} app/city/condition rows, "
          f"{sum(row['e2e_n'] for row in decomposition)} E2E rows including cross-study overlap, "
          f"{len(pipeline)} alternative busy pipelines")
    choices = score_scheduler_choices(extract_schedulers())
    print(f"PASS scheduler/early-drop choice checks: {len(choices)} published workload/app cells")
    headroom, pairs = score_headroom(conditions)
    write_csv("headroom.csv", headroom)
    write_csv("replay_pairs.csv", pairs)
    print(f"PASS replay bounds: {len(headroom)} rows, {len(pairs)} replayed run pairs")

    # The paper's plotting glob ignores the archive's one tracked .txt.back file.
    backup, = [log for log in logs if log.path.suffix == ".back"]
    group = tuple(backup.key.split("/")[1:4])
    tier = backup.path.parent.name.removeprefix("result-")
    key = (*group, tier)
    selected = {k: v for k, v in conditions.items() if k[:3] == group}
    condition = selected[key]
    frames = {path: values for path, values in condition.frames.items() if path != backup.key}
    assert len(frames) == len(condition.frames) - 1
    selected[key] = replace(condition, frames=frames)
    without_backup, backup_pairs = score_headroom(selected, required_arm=tier)
    write_csv("backup_sensitivity.csv", without_backup)
    write_csv("backup_replay_pairs.csv", backup_pairs)
    print(f"PASS replay excluding {backup.path.name}: {len(without_backup)} rows")
    from report import write_report

    write_report(logs, decomposition, pipeline, headroom, choices, backup, frames, without_backup)
    print(f"PASS report regeneration ({perf_counter() - start:.2f} s)")


if __name__ == "__main__":
    main()

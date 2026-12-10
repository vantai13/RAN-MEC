"""Check the saved G0-JB results and evaluate an optimistic latency budget."""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


def check(directory):
    seconds = pd.read_csv(directory / "seconds.csv", dtype={"exp": str})
    sessions = pd.read_csv(directory / "sessions.csv", dtype={"exp": str})
    cells = pd.read_csv(directory / "cells.csv")
    escape = pd.read_csv(directory / "escape.csv", dtype={"exp": str})
    recovery = pd.read_csv(directory / "recovery.csv", dtype={"exp": str})
    decision = json.loads((directory / "summary.json").read_text())
    keys = ["cell", "exp", "direction"]

    assert len(sessions) == 38 and not sessions.duplicated(keys).any()
    assert sessions.status.eq("missing_in_rtp").sum() == 1
    assert not seconds.duplicated(keys + ["second"]).any()
    jb = seconds.jitter_buffer_delay.mul(1000).div(
        seconds.jitter_buffer_emitted_count.replace(0, np.nan)
    )
    np.testing.assert_allclose(jb, seconds.jb_ms, rtol=1e-9, equal_nan=True)
    obs = seconds.owd_ms.notna()
    calculated = (seconds.owd_ms + jb + seconds.proc_ms).where(obs, jb + 30)
    np.testing.assert_allclose(calculated, seconds.e2e_gate_ms, rtol=1e-9, equal_nan=True)
    gates = []
    budget_rows = []
    for row in cells.itertuples():
        use = seconds.cell.eq(row.cell)
        if row.direction != "both":
            use &= seconds.direction.eq(row.direction)
        group = seconds[use]
        duration = group.e2e_gate_ms.count()
        exceeds = group.e2e_gate_ms.gt(150).sum()
        assert (duration, exceeds) == (row.e2e_gate_s, row.e2e_gate_gt150_s)
        call_jb = group.groupby(["exp", "direction"]).jb_ms.median().groupby("exp").median()
        np.testing.assert_allclose(call_jb.median(), row.call_jb_median_ms, rtol=1e-9)
        drop = call_jb.median() < 80 or exceeds < 0.1 * duration
        assert drop == row.drop_cell
        if row.cell.startswith("T-Mobile") and row.direction == "both":
            gates.append(drop)

        # Keep OWD and decode overhead fixed. If JB was > processing due to bin
        # boundaries, the overhead proxy is clipped at zero (no negative service time).
        matched = group.dropna(subset=["owd_ms", "jb_ms", "proc_ms"])
        fixed = matched.owd_ms + (matched.proc_ms - matched.jb_ms).clip(lower=0)
        for cut in (0, 25, 50, 100):
            remaining = fixed + (matched.jb_ms - cut).clip(lower=0)
            budget_rows.append(dict(
                cell=row.cell, direction=row.direction, cut_ms=cut, seconds=len(matched),
                gt150_s=int(remaining.gt(150).sum()),
                gt150_pct=100 * remaining.gt(150).mean() if len(matched) else np.nan,
            ))
    assert len(gates) == 2 and all(gates) == decision["drop_locked_pooled"]

    for _, g in escape.groupby(keys):
        g = g.sort_values("cut_ms")
        assert list(g.cut_ms) == [0, 25, 50, 100] and g.frame_n.nunique() == 1
        assert (g.late - g.baseline_late == g.added_late).all()
        assert g.late.between(0, g.frame_n).all() and g.late.is_monotonic_increasing
    assert escape.loc[escape.cut_ms == 0, "frame_n"].sum() == decision["frames_in_escape_per_cut"]
    paired = recovery.dropna(subset=["jb_minus_jitter_s"])
    assert (paired.jb_recovery_s - paired.jitter_recovery_s == paired.jb_minus_jitter_s).all()
    observed_jb = recovery.dropna(subset=["jb_recovery_s"])
    assert (observed_jb.jb_recovery_s <= observed_jb.jb_observed_s).all()
    pd.DataFrame(budget_rows).to_csv(directory / "budget.csv", index=False, float_format="%.12g")
    print(f"PASS {len(sessions)} direction-session rows, {len(seconds)} seconds, "
          f"{len(cells)} cell/direction rows, {len(escape)} escape rows, "
          f"{len(recovery)} recovery rows; {len(budget_rows)} budget rows written")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path)
    check(parser.parse_args().results)

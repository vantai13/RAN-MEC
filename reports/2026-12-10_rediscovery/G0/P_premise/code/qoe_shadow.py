"""Post-hoc harm check for H-AMP episodes (not part of the locked rule).

Claude, 10/12/2026, after run1. For each main/S2 episode in sessions with aligned
OWD, compare sender-side quality before the event and during the recovery
shadow [t0 + T_net, t0 + T_app] (clipped to 60 s):
  actual send rate (bytes_sent slope), encoder target, QP per frame,
  frame height, sent FPS, and pre-event OWD excess over the session floor.
Usage: python3 -I qoe_shadow.py <dataset_root> <run_dir> <out_dir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import analyze_amp as A

CLIP_MS = 60_000


def video_stats(out_df):
    v = out_df[out_df["kind"] == "video"].copy()
    for c in ("timestamp", "bytes_sent", "target_bitrate", "qp_sum", "frames_encoded", "frame_height", "frames_per_second", "packets_sent"):
        v[c] = pd.to_numeric(v[c], errors="coerce")
    v = v.dropna(subset=["timestamp"]).sort_values("timestamp")
    t = v["timestamp"].to_numpy(float)
    dt = np.diff(t, prepend=np.nan) / 1000.0
    v["send_bps"] = v["bytes_sent"].diff() * 8 / dt
    df = v["frames_encoded"].diff()
    v["qp"] = np.where(df > 0, v["qp_sum"].diff() / df, np.nan)
    return v


def window_mean(v, col, lo, hi):
    m = (v["timestamp"] >= lo) & (v["timestamp"] < hi)
    x = v.loc[m, col].replace([np.inf, -np.inf], np.nan).dropna()
    return float(x.mean()) if len(x) else np.nan


def main():
    root, run, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    sess = pd.read_csv(os.path.join(run, "sessions.csv"))
    eps = pd.read_csv(os.path.join(run, "episodes.csv"))
    ok = sess[sess["align_corr"].fillna(-1) >= 0.5]
    rows, sess_rows = [], []
    for r in ok.itertuples():
        d = os.path.join(root, r.cell, f"data_exp{int(r.exp):04d}")
        s = A.load_session(d)
        _, out_df = A.ssrcs(s[f"out{r.peer}"])
        v = video_stats(out_df)
        # OWD floor and per-episode pre-event queueing
        jf = A.join_frame(s[r.direction])
        vid = set(pd.to_numeric(out_df.loc[out_df["kind"] == "video", "ssrc"], errors="coerce").dropna().astype(np.int64))
        tcol = "t_ue" if r.direction == "up" else "t_core"
        jv = jf[jf["ssrc"].isin(vid)].sort_values(tcol)
        ht = jv[tcol].to_numpy() - r.align_off_ms
        owd = jv["owd"].to_numpy()
        floor = float(np.percentile(owd, 5))
        t_start = v["timestamp"].iloc[0] + A.WARMUP_MS
        steady = v[v["timestamp"] >= t_start]
        lim = (steady["send_bps"] < 0.8 * steady["target_bitrate"]).mean()
        sess_rows.append({"cell": r.cell, "exp": r.exp, "direction": r.direction,
                          "owd_floor_ms": floor, "frac_send_below_80pct_target": float(lim),
                          "median_send_mbps": float(steady["send_bps"].median() / 1e6),
                          "median_target_mbps": float(steady["target_bitrate"].median() / 1e6),
                          "median_qp": float(steady["qp"].median()),
                          "heights": ",".join(str(int(h)) for h in sorted(steady["frame_height"].dropna().unique()))})
        sub = eps[(eps["cell"] == r.cell) & (eps["exp"] == r.exp) & (eps["peer"] == r.peer) & eps["variant"].isin(["main", "S2_encoder"])]
        for e in sub.itertuples():
            tn = e.t_net_owd_ms if np.isfinite(e.t_net_owd_ms) else 0.0
            lo_s, hi_s = e.t0 + tn, e.t0 + min(e.t_app_ms, CLIP_MS)
            m_pre = (ht >= e.t0 - 5000) & (ht < e.t0 - 1000)
            row = {"cell": r.cell, "exp": r.exp, "direction": r.direction, "variant": e.variant, "t0": e.t0,
                   "kind": e.kind, "t_app_s": e.t_app_ms / 1000, "t_net_s": tn / 1000, "censored": e.censored,
                   "pre_owd_excess_ms": float(np.median(owd[m_pre]) - floor) if m_pre.sum() > 20 else np.nan,
                   "shadow_s": max(0.0, (hi_s - lo_s) / 1000)}
            for col in ("send_bps", "target_bitrate", "qp", "frame_height", "frames_per_second"):
                row[f"pre_{col}"] = window_mean(v, col, e.t0 - 5000, e.t0)
                row[f"sh_{col}"] = window_mean(v, col, lo_s, hi_s) if hi_s > lo_s else np.nan
            rows.append(row)
    pd.DataFrame(sess_rows).to_csv(os.path.join(out, "qoe_sessions.csv"), index=False)
    pd.DataFrame(rows).to_csv(os.path.join(out, "qoe_episodes.csv"), index=False)


if __name__ == "__main__":
    main()

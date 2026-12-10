"""Post-hoc hand calculation: which recovery-shadow time could the existing libwebrtc
'probe after large drop' path (RequestProbe; ALR or WebRTC-BweRapidRecoveryExperiment)
plausibly remove? Claude, 10/12/2026. Approximations from logs, not a GCC replay:
 (a) episode has a >=34% fall of the target (min_frac <= 0.66);
 (b) trendline shows overusing -> underusing -> normal within 5 s of t0 (recovered_from_overuse);
 (c) previous episode t0 at least 5 s earlier (min time between probes);
 (d) DCI capacity (50% haircut) in the episode >= 0.85 * ref (probe would succeed).
Usage: python3 -I escape_coverage.py <dataset_root> <run_dir> <cap_dir>
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import analyze_amp as A

root, run, capd = sys.argv[1:4]
eps = pd.read_csv(os.path.join(run, "episodes.csv"))
sess = pd.read_csv(os.path.join(run, "sessions.csv"))
cap = pd.read_csv(os.path.join(capd, "capacity_episodes.csv"))
m = eps[(eps.variant == "main") & (eps.cell == "T-Mobile_15MHz") & eps.exp.isin([416, 417, 418, 422])].copy()
rows = []
for (exp, peer), g in m.groupby(["exp", "peer"]):
    d = os.path.join(root, "T-Mobile_15MHz", f"data_exp{exp:04d}")
    tr_t, tr_s = A.trendline(A.load_session(d)[f"gcc{peer}"])
    prev = -1e18
    for e in g.sort_values("t0").itertuples():
        w = (tr_t >= e.t0) & (tr_t <= e.t0 + 5000)
        st = tr_s[w]
        rec = False
        for i in range(1, len(st)):
            if st[i] == "normal" and st[i - 1] == "underusing":
                rec = True
                break
        c = cap[(cap.exp == exp) & (np.isclose(cap.t0, e.t0))]
        capok = bool(len(c)) and np.isfinite(c.ep_cap_mbps.iloc[0]) and 0.5 * c.ep_cap_mbps.iloc[0] * 1e6 >= 0.85 * e.ref_bps
        rows.append({"exp": exp, "direction": e.direction, "t0": e.t0, "t_app_s": e.t_app_ms / 1000, "shadow_s": max(0.0, (e.t_app_ms - (e.t_net_owd_ms if np.isfinite(e.t_net_owd_ms) else 0)) / 1000),
                     "a_big_drop": e.min_frac <= 0.66, "b_recovered": rec, "c_spacing": e.t0 - prev >= 5000, "d_cap": capok})
        prev = e.t0
r = pd.DataFrame(rows)
r["all"] = r.a_big_drop & r.b_recovered & r.c_spacing & r.d_cap
r.to_csv(os.path.join(capd, "escape_coverage.csv"), index=False)
for k in ["a_big_drop", "b_recovered", "c_spacing", "d_cap", "all"]:
    print(f"{k}: episodes {int(r[k].sum())}/{len(r)}, shadow time covered {r.loc[r[k], 'shadow_s'].sum():.0f}/{r.shadow_s.sum():.0f} s")
print(r.groupby("direction")[["a_big_drop","b_recovered","c_spacing","d_cap","all"]].mean().round(2))

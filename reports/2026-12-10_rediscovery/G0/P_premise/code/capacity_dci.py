"""Shadow clause of the locked G0 rule, from DCI logs (CHOICES.md section 7).

Claude, 10/12/2026, after Codex quota. Written after run1 (run1 outcomes for
the ratio clause were seen; the shadow clause was not computed before this file).

Capacity for the UE in direction X over a 1-s window ending at t:
    cap = bits_per_prb_ue * (N_PRB * slots_per_s - PRB_used_by_other_RNTIs)
bits_per_prb_ue = median TBS/PRB of the UE's own grants (DCI 0_1 for up,
1_1 for down) in the last 1 s, carried forward up to 5 s.
Only T-Mobile 15 MHz FDD is computed: N_PRB=79 (max PRB index seen), 15 kHz
SCS so 1000 slots/s per direction. Known biases (both overstate capacity):
sniffer decode misses lower PRB_other; an uplink-power-limited UE cannot keep
its MCS on more PRBs. Sensitivity: 50% haircut on cap.
Shadow = time inside main episodes [t0, t0+T_app] with target < 0.9 ref and
cap >= 1.5 * target, divided by session time after warm-up.
Usage: python3 -I capacity_dci.py <dataset_root> <run_dir> <out_dir>
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import analyze_amp as A

N_PRB, SLOTS = 79, 1000
FMT = {"up": "0_1", "down": "1_1"}


def per_second(dci, rnti, fmt):
    d = dci[dci["dci_format"] == fmt]
    sec = np.floor(d["timestamp"].to_numpy() * 1000.0 / 1000.0).astype(np.int64)  # epoch second
    d = d.assign(sec=sec)
    own = d[d["rnti"] == rnti]
    oth = d[d["rnti"] != rnti]
    o = own[own["transport_block_size"] > 0]
    bpp = (o["transport_block_size"] / o["frequency_length"]).groupby(o["sec"]).median()
    own_bits = own.groupby("sec")["transport_block_size"].sum()
    prb_oth = oth.groupby("sec")["frequency_length"].sum()
    idx = np.arange(sec.min(), sec.max() + 1)
    df = pd.DataFrame(index=idx)
    df["bpp"] = bpp.reindex(idx).ffill(limit=5)
    df["prb_oth"] = prb_oth.reindex(idx).fillna(0)
    df["own_bps"] = own_bits.reindex(idx).fillna(0)
    df["cap_bps"] = df["bpp"] * (N_PRB * SLOTS - df["prb_oth"]).clip(lower=0)
    df["oth_util"] = df["prb_oth"] / (N_PRB * SLOTS)
    return df


def main():
    root, run, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    sess = pd.read_csv(os.path.join(run, "sessions.csv"))
    eps = pd.read_csv(os.path.join(run, "episodes.csv"))
    ok = sess[(sess["cell"] == "T-Mobile_15MHz") & (sess["align_corr"].fillna(-1) >= 0.5)]
    res, ep_rows = [], []
    for exp, g in ok.groupby("exp"):
        d = os.path.join(root, "T-Mobile_15MHz", f"data_exp{int(exp):04d}")
        rntis = [int(x) for x in open(os.path.join(d, "rnti.txt")).read().replace(",", " ").split() if x.strip().isdigit()]
        dci = pd.read_csv(os.path.join(d, "dcilog.csv"), index_col=False, low_memory=False,
                          usecols=["timestamp", "rnti", "dci_format", "frequency_length", "transport_block_size", "mcs_index"])
        if not rntis:
            continue
        # RNTI switching (0417): treat all listed RNTIs as the UE
        dci["rnti"] = np.where(dci["rnti"].isin(rntis), -1, dci["rnti"])
        for r in g.itertuples():
            cs = per_second(dci, -1, FMT[r.direction])
            s = A.load_session(d)
            _, out_df = A.ssrcs(s[f"out{r.peer}"])
            t, v = A.target_series(s[f"gcc{r.peer}"], "gcc")
            ep_t = t + r.align_off_ms  # host ms -> epoch ms
            sec = np.floor(ep_t / 1000.0).astype(np.int64)
            cap = cs["cap_bps"].reindex(sec).to_numpy()
            start = t[0] + A.WARMUP_MS
            dur = t[-1] - start
            dt = np.diff(t, append=t[-1])
            sub = eps[(eps["cell"] == "T-Mobile_15MHz") & (eps["exp"] == exp) & (eps["peer"] == r.peer) & (eps["variant"] == "main")]
            in_ep = np.zeros(len(t), bool)
            below = np.zeros(len(t), bool)
            for e in sub.itertuples():
                m = (t >= e.t0) & (t < e.t0 + e.t_app_ms)
                in_ep |= m
                below |= m & (v < 0.9 * e.ref_bps)
            have = np.isfinite(cap)
            for hc in (1.0, 0.5):
                sh = below & have & (hc * cap >= 1.5 * v)
                res.append({"exp": exp, "direction": r.direction, "haircut": hc,
                            "shadow_s": float(dt[sh].sum() / 1000), "below_s": float(dt[below].sum() / 1000),
                            "below_no_cap_s": float(dt[below & ~have].sum() / 1000), "dur_s": dur / 1000,
                            "shadow_frac": float(dt[sh].sum() / dur)})
            # per-episode context: other-UE PRB use and UE bits/PRB before vs during
            for e in sub.itertuples():
                es = (e.t0 + r.align_off_ms) / 1000.0
                pre = cs.loc[int(es) - 5:int(es) - 1]
                dur_ep = cs.loc[int(es) + 1:int(es + min(e.t_app_ms, 60000) / 1000)]
                ep_rows.append({"exp": exp, "direction": r.direction, "t0": e.t0, "t_app_s": e.t_app_ms / 1000,
                                "ref_mbps": e.ref_bps / 1e6,
                                "pre_oth_util": pre["oth_util"].mean(), "ep_oth_util": dur_ep["oth_util"].mean(),
                                "pre_bpp": pre["bpp"].mean(), "ep_bpp": dur_ep["bpp"].mean(),
                                "pre_cap_mbps": pre["cap_bps"].mean() / 1e6, "ep_cap_mbps": dur_ep["cap_bps"].mean() / 1e6,
                                "pre_own_mbps": pre["own_bps"].mean() / 1e6, "ep_own_mbps": dur_ep["own_bps"].mean() / 1e6})
    r = pd.DataFrame(res)
    r.to_csv(os.path.join(out, "shadow_by_session.csv"), index=False)
    pd.DataFrame(ep_rows).to_csv(os.path.join(out, "capacity_episodes.csv"), index=False)
    summ = {}
    for hc, g in r.groupby("haircut"):
        summ[f"haircut_{hc}"] = {"shadow_frac_cell": float(g["shadow_s"].sum() / g["dur_s"].sum()),
                                 "below_frac_cell": float(g["below_s"].sum() / g["dur_s"].sum()),
                                 "below_no_cap_frac": float(g["below_no_cap_s"].sum() / g["dur_s"].sum())}
    json.dump(summ, open(os.path.join(out, "shadow_summary.json"), "w"), indent=1)
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()

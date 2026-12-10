"""G0-P premise check for H-AMP on the Domino PDC traces.

Claude implemented after Codex quota (10/12/2026). Follows CHOICES.md
(sha 462961ea) and CHOICES_ADDENDUM.md (sha b336a5a2). Read-only on data.

Usage: python3 -I analyze_amp.py <dataset_root> <out_dir>
"""

import argparse
import glob
import json
import math
import os
import re
import sys

import numpy as np
import pandas as pd

CELLS = ["T-Mobile_15MHz", "T-Mobile_100MHz", "Private_Amarisoft", "Private_Mosolabs"]
WARMUP_MS = 30_000
REF_MS = 5_000
DROP_WIN_MS = 1_000
DIP_SEARCH_MS = 2_000
MERGE_MS = 1_000
OWD_BASE_MS = 10_000
OWD_MARGIN = 20.0
OWD_WIN_MS = 200
STAY_MS = 1_000
GRID_MS = 50
TNET_FLOOR_MS = 1_000


def read(path):
    # rows carry a trailing comma; index_col=False stops pandas from shifting columns
    return pd.read_csv(path, low_memory=False, index_col=False)


GCC_COLS = ["timestamp_ms", "component", "peer_id", "modified_trend", "threshold", "bandwidth_state",
            "target_bitrate_bps", "loss_based_target_rate_bps", "pushback_target_rate_bps",
            "stable_target_rate_bps", "fraction_loss", "outstanding_bytes", "time_window_ms", "data_window_bytes"]


def read_gcc(path):
    # older sessions have an 11-column header and ragged rows; pad to the 14-column schema
    with open(path, encoding="utf-8", errors="replace") as f:
        head = f.readline().strip().split(",")
    assert head == GCC_COLS[:len(head)], (path, head)
    return pd.read_csv(path, names=GCC_COLS, skiprows=1, low_memory=False, index_col=False)


def one(pattern):
    hits = sorted(glob.glob(pattern))
    return hits[0] if hits else None


def load_session(d):
    s = {"dir": d}
    for k in (1, 2):
        s[f"gcc{k}"] = one(os.path.join(d, f"*-gcc-{k}.csv"))
        s[f"out{k}"] = one(os.path.join(d, f"*-out-rtp-{k}.csv"))
    s["up"] = one(os.path.join(d, "*-join-pkts-up.csv"))
    s["down"] = one(os.path.join(d, "*-join-pkts-down.csv"))
    notes = os.path.join(d, "notes.txt")
    s["notes"] = open(notes, encoding="utf-8", errors="replace").read().strip().replace("\n", " | ") if os.path.exists(notes) else ""
    return s


def ssrcs(out_path):
    df = read(out_path)
    return set(pd.to_numeric(df["ssrc"], errors="coerce").dropna().astype(np.int64)), df


def join_frame(path):
    df = read(path)
    t_ue = df["ts_s_ue"].astype(np.float64) * 1000.0 + df["ts_us_ue"].astype(np.float64) / 1000.0
    t_core = df["ts_s_core"].astype(np.float64) * 1000.0 + df["ts_us_core"].astype(np.float64) / 1000.0
    return pd.DataFrame({"ssrc": df["rtp_ssrc"].astype(np.int64), "t_ue": t_ue, "t_core": t_core,
                         "len": df["frame_len"].astype(np.float64), "owd": df["owd_ms"].astype(np.float64)})


def target_series(gcc_path, source, out_df=None):
    if source == "gcc":
        g = read_gcc(gcc_path)
        nc = g[g["component"] == "network_controller"]
        t = nc["timestamp_ms"].to_numpy(np.float64)
        v = pd.to_numeric(nc["pushback_target_rate_bps"], errors="coerce").to_numpy(np.float64)
    else:
        vid = out_df[out_df["kind"] == "video"]
        t = vid["timestamp"].to_numpy(np.float64)
        v = pd.to_numeric(vid["target_bitrate"], errors="coerce").to_numpy(np.float64)
    ok = np.isfinite(t) & np.isfinite(v)
    t, v = t[ok], v[ok]
    o = np.argsort(t, kind="stable")
    return t[o], v[o]


def trendline(gcc_path):
    g = read_gcc(gcc_path)
    tr = g[g["component"] == "trendline"]
    return tr["timestamp_ms"].to_numpy(np.float64), tr["bandwidth_state"].astype(str).to_numpy()


def candidates(t, v, tr_t, tr_s, drop_frac, start):
    cand = []
    s = pd.Series(v, index=pd.to_datetime(t, unit="ms"))
    prior_max = s.rolling(f"{DROP_WIN_MS}ms", closed="left").max().to_numpy()
    hit = (t >= start) & np.isfinite(prior_max) & (v <= (1.0 - drop_frac) * prior_max)
    cand += [(x, "drop") for x in t[hit]]
    if tr_t is not None and len(tr_t):
        over = tr_s == "overusing"
        first = over & ~np.concatenate([[False], over[:-1]])
        cand += [(x, "overuse") for x in tr_t[first & (tr_t >= start)]]
    cand.sort()
    return cand


def episodes(t, v, cand, merge=True):
    out = []
    active_end = -math.inf
    last_t0 = -math.inf
    t_end = t[-1]
    for c, kind in cand:
        if merge and c < active_end:
            continue
        if c - last_t0 < MERGE_MS:
            continue
        w = (t >= c - REF_MS) & (t < c)
        if not w.any():
            continue
        ref = float(v[w].mean())
        after = t >= c
        dip_idx = np.where(after & (t <= c + DIP_SEARCH_MS) & (v < 0.9 * ref))[0]
        e = {"t0": c, "kind": kind, "ref_bps": ref, "dip": bool(len(dip_idx)), "near_end": bool(t_end - c < 10_000)}
        if not len(dip_idx):
            e.update(t_app_ms=0.0, censored=False, min_frac=float(v[after & (t <= c + DIP_SEARCH_MS)].min() / ref) if (after & (t <= c + DIP_SEARCH_MS)).any() else 1.0)
            rec_t = c
        else:
            d = dip_idx[0]
            back = np.where((np.arange(len(t)) > d) & (v >= 0.9 * ref))[0]
            if len(back):
                rec_t = t[back[0]]
                e.update(t_app_ms=rec_t - c, censored=False)
            else:
                rec_t = math.inf
                e.update(t_app_ms=t_end - c, censored=True)
            seg = (t >= c) & (t <= min(rec_t, t_end))
            e["min_frac"] = float(v[seg].min() / ref)
        out.append(e)
        last_t0 = c
        active_end = rec_t
    return out


def align(out_df, jt, jlen):
    vid = out_df[out_df["kind"] == "video"]
    th = vid["timestamp"].to_numpy(np.float64)
    b = pd.to_numeric(vid["bytes_sent"], errors="coerce").to_numpy(np.float64)
    p = pd.to_numeric(vid["packets_sent"], errors="coerce").to_numpy(np.float64)
    ok = np.isfinite(th) & np.isfinite(b) & np.isfinite(p)
    th, b, p = th[ok], b[ok], p[ok]
    o = np.argsort(th, kind="stable")
    th, b, p = th[o], b[o], p[o]
    if not (p > 0).any() or len(jt) < 100:
        return None, 0.0
    off0 = jt[0] - th[np.argmax(p > 0)]
    edges = np.arange(th[0], th[-1], 100.0)
    r_out = np.diff(np.interp(edges, th, b))
    cumj = np.concatenate([[0.0], np.cumsum(jlen)])
    best_c, best_off = -2.0, None
    for lag in np.arange(-5000.0, 5001.0, 10.0):
        off = off0 + lag
        idx = np.searchsorted(jt, edges + off, side="right")
        r_j = np.diff(cumj[idx])
        if r_j.std() == 0 or r_out.std() == 0:
            continue
        c = float(np.corrcoef(r_out, r_j)[0, 1])
        if c > best_c:
            best_c, best_off = c, off
    return best_off, best_c


def owd_grid(host_t, owd):
    o = np.argsort(host_t, kind="stable")
    pt, raw = np.asarray(host_t, np.float64)[o], np.asarray(owd, np.float64)[o]
    s = pd.Series(raw, index=pd.to_datetime(pt, unit="ms"))
    med = s.rolling(f"{OWD_WIN_MS}ms").median()
    grid = np.arange(pt[0], pt[-1], GRID_MS)
    i = np.searchsorted(pt, grid, side="right") - 1
    val = med.to_numpy()[np.clip(i, 0, None)]
    stale = (i < 0) | (grid - pt[np.clip(i, 0, None)] > OWD_WIN_MS)
    val = np.where(stale, np.nan, val)
    return grid, val, pt, raw


def t_net_owd(c, grid, val, pt, raw):
    w = (pt >= c - OWD_BASE_MS) & (pt < c)
    if w.sum() < 20:
        return None, None, "few_baseline_pkts"
    thr = float(np.median(raw[w])) + OWD_MARGIN
    below = np.isfinite(val) & (val < thr)
    n = int(STAY_MS / GRID_MS)
    start = np.searchsorted(grid, c)
    if start >= len(grid):
        return None, thr, "after_owd_end"
    # first index j>=start with below[j:j+n+1] all true
    b = below[start:].astype(np.int64)
    if len(b) <= n:
        return None, thr, "too_short"
    cs = np.concatenate([[0], np.cumsum(b)])
    run = cs[n + 1:] - cs[:-(n + 1)]
    ok = np.where(run == n + 1)[0]
    if not len(ok):
        return float(grid[-1] - c), thr, "censored"
    return float(grid[start + ok[0]] - c), thr, "ok"


def t_net_trend(c, tr_t, tr_s):
    if not len(tr_t) or c > tr_t[-1]:
        return None, "after_trendline_end"
    i0 = np.searchsorted(tr_t, c)
    norm = tr_s == "normal"
    for i in range(i0, len(tr_t)):
        if not norm[i]:
            continue
        j = np.searchsorted(tr_t, tr_t[i] + STAY_MS, side="right")
        if j > len(tr_t) - 1 and tr_t[-1] < tr_t[i] + STAY_MS:
            return float(tr_t[-1] - c), "censored"
        if norm[i:j].all():
            return float(max(tr_t[i] - c, 0.0)), "ok"
    return float(tr_t[-1] - c), "censored"


def union_len(intervals):
    tot, cur_s, cur_e = 0.0, None, None
    for s, e in sorted(intervals):
        if e <= s:
            continue
        if cur_e is None or s > cur_e:
            if cur_e is not None:
                tot += cur_e - cur_s
            cur_s, cur_e = s, e
        else:
            cur_e = max(cur_e, e)
    if cur_e is not None:
        tot += cur_e - cur_s
    return tot


def km_median(times, censored):
    times = np.asarray(times, float)
    cens = np.asarray(censored, bool)
    if not len(times):
        return None
    order = np.lexsort((cens, times))
    times, cens = times[order], cens[order]
    surv, n = 1.0, len(times)
    for i, (x, c) in enumerate(zip(times, cens)):
        at_risk = n - i
        if not c:
            surv *= 1.0 - 1.0 / at_risk
        if surv <= 0.5:
            return float(x)
    return None  # median not reached


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("out")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    sess_rows, ep_rows = [], []
    mapping_ok = []
    for cell in CELLS:
        for d in sorted(glob.glob(os.path.join(a.root, cell, "data_exp*"))):
            s = load_session(d)
            exp = os.path.basename(d).replace("data_exp", "")
            has_join = bool(s["up"] and s["down"])
            joins = {}
            if has_join:
                joins = {"up": join_frame(s["up"]), "down": join_frame(s["down"])}
            for k in (1, 2):
                if not s[f"gcc{k}"] or not s[f"out{k}"]:
                    sess_rows.append({"cell": cell, "exp": exp, "peer": k, "status": "missing_files"})
                    continue
                ss, out_df = ssrcs(s[f"out{k}"])
                direction, map_src = None, None
                if has_join:
                    up_hit = len(ss & set(joins["up"]["ssrc"].unique()))
                    dn_hit = len(ss & set(joins["down"]["ssrc"].unique()))
                    if up_hit and not dn_hit:
                        direction = "up"
                    elif dn_hit and not up_hit:
                        direction = "down"
                    map_src = "ssrc"
                    if direction:
                        mapping_ok.append((k == 2 and direction == "up") or (k == 1 and direction == "down"))
                else:
                    direction = "up" if k == 2 else "down"
                    map_src = "convention"
                row = {"cell": cell, "exp": exp, "peer": k, "direction": direction, "map_src": map_src,
                       "notes": s["notes"]}
                if direction is None:
                    row["status"] = "unmapped"
                    sess_rows.append(row)
                    continue
                tr_t, tr_s = trendline(s[f"gcc{k}"])
                # OWD alignment
                owd = None
                if has_join:
                    jf = joins[direction]
                    vid_ss = set(pd.to_numeric(out_df.loc[out_df["kind"] == "video", "ssrc"], errors="coerce").dropna().astype(np.int64))
                    jv = jf[jf["ssrc"].isin(vid_ss)]
                    tcol = "t_ue" if direction == "up" else "t_core"
                    jv = jv.sort_values(tcol)
                    jt = jv[tcol].to_numpy()
                    off, corr = align(out_df, jt, jv["len"].to_numpy())
                    row.update(align_corr=corr, align_off_ms=off, video_pkts=len(jv))
                    if off is not None and corr >= 0.5:
                        owd = owd_grid(jt - off, jv["owd"].to_numpy())
                        row["owd_median_ms"] = float(np.median(jv["owd"]))
                    else:
                        row["owd_status"] = "unaligned"
                for variant, src, frac, merge in (("main", "gcc", 0.2, True), ("S2_encoder", "out", 0.2, True),
                                                  ("S3_drop30", "gcc", 0.3, True), ("S4_nomerge", "gcc", 0.2, False)):
                    t, v = target_series(s[f"gcc{k}"], src, out_df)
                    if len(t) < 100:
                        continue
                    start = t[0] + WARMUP_MS
                    dur = t[-1] - start
                    cand = candidates(t, v, tr_t, tr_s, frac, start)
                    eps = episodes(t, v, cand, merge=merge)
                    if variant == "main":
                        row.update(status="ok", dur_s=dur / 1000.0, n_cand=len(cand), n_ep=len(eps),
                                   ep_per_min=len(eps) / (dur / 60000.0) if dur > 0 else None,
                                   target_p50=float(np.median(v[t >= start])), target_p90=float(np.percentile(v[t >= start], 90)),
                                   target_max=float(v[t >= start].max()))
                    for e in eps:
                        tn_owd = tn_thr = tn_status = None
                        if owd is not None:
                            tn_owd, tn_thr, tn_status = t_net_owd(e["t0"], *owd)
                        tn_tr, tn_tr_status = t_net_trend(e["t0"], tr_t, tr_s) if len(tr_t) else (None, "no_trendline")
                        ep_rows.append({"cell": cell, "exp": exp, "peer": k, "direction": direction, "variant": variant,
                                        "dur_ms": dur, **e, "t_net_owd_ms": tn_owd, "owd_thr_ms": tn_thr,
                                        "t_net_owd_status": tn_status, "t_net_trend_ms": tn_tr,
                                        "t_net_trend_status": tn_tr_status})
                sess_rows.append(row)
    sess = pd.DataFrame(sess_rows)
    eps = pd.DataFrame(ep_rows)
    sess.to_csv(os.path.join(a.out, "sessions.csv"), index=False)
    eps.to_csv(os.path.join(a.out, "episodes.csv"), index=False)

    convention_holds = bool(mapping_ok) and all(mapping_ok)
    summary = {"mapping_checks": len(mapping_ok), "convention_holds": convention_holds, "cells": {}}
    for variant in ("main", "S2_encoder", "S3_drop30", "S4_nomerge", "S1_trend"):
        vname = "main" if variant == "S1_trend" else variant
        sub = eps[eps["variant"] == vname].copy()
        if variant == "S1_trend":
            if not convention_holds:
                sub = sub.merge(sess[["cell", "exp", "peer", "map_src"]], on=["cell", "exp", "peer"])
                sub = sub[sub["map_src"] == "ssrc"]
            sub["t_net_ms"] = sub["t_net_trend_ms"]
        else:
            joined = sess[sess.get("align_corr", pd.Series(dtype=float)).fillna(-1) >= 0.5][["cell", "exp", "peer"]]
            sub = sub.merge(joined, on=["cell", "exp", "peer"])
            sub["t_net_ms"] = sub["t_net_owd_ms"]
        sub = sub[sub["t_net_ms"].notna()]
        sub["ratio"] = sub["t_app_ms"] / np.maximum(sub["t_net_ms"], TNET_FLOOR_MS)
        for cell in CELLS:
            for dirn in ("all", "up", "down"):
                x = sub[sub["cell"] == cell]
                if dirn != "all":
                    x = x[x["direction"] == dirn]
                if not len(x):
                    continue
                dips = x[x["dip"]]
                # shadow proxy per (exp, peer)
                sh_num = sh_den = rec_num = 0.0
                for (_, _), g in x.groupby(["exp", "peer"]):
                    ivs = [(r.t0 + max(r.t_net_ms, 0.0), r.t0 + r.t_app_ms) for r in g.itertuples() if r.t_app_ms > r.t_net_ms]
                    sh_num += union_len(ivs)
                    rec_num += union_len([(r.t0, r.t0 + r.t_app_ms) for r in g.itertuples()])
                    sh_den += g["dur_ms"].iloc[0]
                key = f"{variant}|{cell}|{dirn}"
                summary["cells"][key] = {
                    "n_ep": int(len(x)), "n_dip": int(len(dips)), "n_censored": int(x["censored"].sum()),
                    "n_tnet_censored": int((x.get("t_net_owd_status", pd.Series(dtype=str)) == "censored").sum()) if variant != "S1_trend" else int((x["t_net_trend_status"] == "censored").sum()),
                    "median_ratio_all": float(x["ratio"].median()),
                    "median_ratio_dip": float(dips["ratio"].median()) if len(dips) else None,
                    "median_t_app_s_raw": float(x["t_app_ms"].median() / 1000),
                    "km_median_t_app_dip_s": (lambda m: None if m is None else m / 1000)(km_median(dips["t_app_ms"], dips["censored"])) if len(dips) else None,
                    "median_t_net_s": float(x["t_net_ms"].median() / 1000),
                    "p90_t_app_s": float(x["t_app_ms"].quantile(0.9) / 1000),
                    "n_t_app_over_30s": int((x["t_app_ms"] > 30000).sum()),
                    "shadow_proxy_frac": sh_num / sh_den if sh_den else None,
                    "recovery_time_frac": rec_num / sh_den if sh_den else None,
                    "total_dur_min": sh_den / 60000.0,
                }
    # kill rule on main variant
    kill = {}
    for cell in ("T-Mobile_15MHz", "T-Mobile_100MHz"):
        m = summary["cells"].get(f"main|{cell}|all")
        kill[cell] = {"ratio_clause": None if m is None else (m["median_ratio_all"] < 2.0),
                      "shadow_clause": "NOT_EVALUABLE"}
    summary["kill_rule_main"] = kill
    with open(os.path.join(a.out, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, default=float)
    print(json.dumps(kill, indent=1))


if __name__ == "__main__":
    main()

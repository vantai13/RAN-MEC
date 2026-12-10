"""Plot one event window: GCC targets, encoder target, FPS and OWD. Claude, 10/12/2026 (exploratory)."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analyze_amp as A

d, peer, t0, pre, post, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
s = A.load_session(d)
g = A.read_gcc(s[f"gcc{peer}"])
ss, o = A.ssrcs(s[f"out{peer}"])
lo, hi = t0 - pre * 1000, t0 + post * 1000
fig, ax = plt.subplots(3, 1, figsize=(9, 7), sharex=True)
nc = g[(g.component == "network_controller") & (g.timestamp_ms.between(lo, hi))]
db = g[(g.component == "delay_bwe") & (g.timestamp_ms.between(lo, hi))]
tl = g[(g.component == "trendline") & (g.timestamp_ms.between(lo, hi))]
x = lambda t: (np.asarray(t, float) - t0) / 1000
for col, lab in (("pushback_target_rate_bps", "pushback"), ("loss_based_target_rate_bps", "loss-based"), ("stable_target_rate_bps", "stable")):
    ax[0].plot(x(nc.timestamp_ms), pd.to_numeric(nc[col]) / 1e6, label=lab, lw=1)
ax[0].plot(x(db.timestamp_ms), pd.to_numeric(db.target_bitrate_bps) / 1e6, ".", ms=3, label="delay-based")
v = o[(o.kind == "video") & (o.timestamp.between(lo, hi))]
ax[0].plot(x(v.timestamp), pd.to_numeric(v.target_bitrate) / 1e6, label="encoder target", lw=1.5, color="k")
ax[0].set_ylabel("Mbps"); ax[0].legend(fontsize=7, ncol=3)
over = tl[tl.bandwidth_state == "overusing"]
ax[0].plot(x(over.timestamp_ms), np.zeros(len(over)), "r|", ms=10)
ax[1].plot(x(v.timestamp), pd.to_numeric(v.frames_per_second), label="sent FPS")
ax[1].plot(x(v.timestamp), pd.to_numeric(v.frame_height) / 20, label="height/20")
ax[1].legend(fontsize=7)
if len(sys.argv) > 7:
    direction = sys.argv[7]
    jf = A.join_frame(s[direction])
    vid = set(pd.to_numeric(o.loc[o.kind == "video", "ssrc"]).dropna().astype(np.int64))
    jv = jf[jf.ssrc.isin(vid)].sort_values("t_ue" if direction == "up" else "t_core")
    jt = jv["t_ue" if direction == "up" else "t_core"].to_numpy()
    off, c = A.align(o, jt, jv.len.to_numpy())
    ht = jt - off
    m = (ht > lo) & (ht < hi)
    ax[2].plot(x(ht[m]), jv.owd.to_numpy()[m], ",", alpha=0.5)
    ax[2].set_ylabel(f"OWD ms (align r={c:.2f})")
ax[2].set_xlabel("s from t0")
fig.tight_layout(); fig.savefig(out, dpi=110)

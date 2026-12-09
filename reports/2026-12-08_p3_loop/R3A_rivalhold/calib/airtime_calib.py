"""R3A calibration on TRAIN seeds only (18000-18009). Claude 09/12/2026.
Cumulative extra airtime C(t) = sum over [anchor, t] of max(0, p/capA_s - p/capB_s), capacities smoothed
causally over the last SMOOTH slots. Prints quantiles of C at hold lengths 50/100/200/320 ms."""
import json, sys
from dataclasses import replace
import numpy as np
from p3m.mobility import Cell, SLOT_MS, EpisodeInputs
from p3m.migration import slots

SMOOTH = 16
def causal_mean(x, k):
    c = np.cumsum(np.r_[0., x])
    i = np.arange(1, len(x)+1)
    lo = np.maximum(0, i-k)
    return (c[i]-c[lo])/(i-lo)

cells = [Cell(**json.loads(l)) for l in open(sys.argv[1]) if l.strip()]
sel = [c for c in cells if c.env == sys.argv[2] and c.size == float(sys.argv[3]) and c.bw == float(sys.argv[4])]
print(len(sel), "cells")
out = {50: [], 100: [], 200: [], 320: []}
sa_at = {50: [], 100: [], 200: [], 320: []}
for c in sel[:int(sys.argv[5])]:
    for seed in range(18000, 18010):
        try:
            ep = EpisodeInputs(c, seed)
        except Exception as e:
            continue
        if not ep.attainable:
            continue
        p = ep.traffic.frame_mean * c.fps * SLOT_MS / 1000
        lo = ep.anchor - SMOOTH
        a = causal_mean(ep.capacity[0, lo:ep.limit+1].astype(float), SMOOTH)[SMOOTH:]
        b = causal_mean(ep.capacity[1, lo:ep.limit+1].astype(float), SMOOTH)[SMOOTH:]
        sa, sb = p/np.maximum(a, 1), p/np.maximum(b, 1)
        cum = np.cumsum(np.maximum(0, sa-sb))
        for ms in out:
            k = min(slots(ms, SLOT_MS), len(cum)-1)
            out[ms].append(cum[k]); sa_at[ms].append(sa[k])
for ms in out:
    v = np.array(out[ms]); s = np.array(sa_at[ms])
    if len(v):
        print(ms, "ms n", len(v), "C q25/50/75/90", np.round(np.quantile(v, [.25,.5,.75,.9]), 1), "shareA q50/90", np.round(np.quantile(s, [.5,.9]), 2))

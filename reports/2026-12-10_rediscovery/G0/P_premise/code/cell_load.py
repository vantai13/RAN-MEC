"""Session-level cell load from DCI logs (T-Mobile 15 MHz FDD, 79 PRB, 1000 slots/s).
Claude, 10/12/2026, post hoc. Prints per session: UE share and other-RNTI share of PRBs,
UE median bits/PRB, per direction.
"""
import os, sys
import numpy as np, pandas as pd
root = sys.argv[1]
rows = []
for exp in ["0416", "0417", "0418", "0422", "0502", "0503", "0504", "0509"]:
    d = os.path.join(root, "T-Mobile_15MHz", f"data_exp{exp}")
    txt = open(os.path.join(d, "rnti.txt")).read().replace(",", " ").split()
    rn = [int(x) for x in txt if x.isdigit()]
    dci = pd.read_csv(os.path.join(d, "dcilog.csv"), index_col=False, low_memory=False,
                      usecols=["timestamp", "rnti", "dci_format", "frequency_length", "transport_block_size"])
    # May logs repeat the header line between chunks; drop those rows
    for c in ("timestamp", "rnti", "frequency_length", "transport_block_size"):
        dci[c] = pd.to_numeric(dci[c], errors="coerce")
    dci = dci.dropna(subset=["timestamp", "rnti", "frequency_length", "transport_block_size"])
    if not rn:  # no listed RNTI: take the RNTI with most grants
        rn = [int(dci["rnti"].value_counts().index[0])]
    secs = dci["timestamp"].max() - dci["timestamp"].min()
    for fmt, dirn in (("0_1", "up"), ("1_1", "down")):
        x = dci[dci["dci_format"] == fmt]
        own = x[x["rnti"].isin(rn)]
        oth = x[~x["rnti"].isin(rn)]
        o = own[own["transport_block_size"] > 0]
        sec_oth = oth.groupby(np.floor(oth["timestamp"]))["frequency_length"].sum() / 79000
        rows.append({"exp": exp, "dir": dirn, "minutes": secs / 60, "ue_prb_share": own["frequency_length"].sum() / (79000 * secs),
                     "oth_prb_share": oth["frequency_length"].sum() / (79000 * secs),
                     "oth_p90_1s": float(sec_oth.reindex(np.arange(np.floor(dci.timestamp.min()), np.floor(dci.timestamp.max()) + 1)).fillna(0).quantile(0.9)),
                     "ue_bits_per_prb": float((o["transport_block_size"] / o["frequency_length"]).median()),
                     "ue_mbps": own["transport_block_size"].sum() / secs / 1e6, "n_rnti_listed": len(rn)})
print(pd.DataFrame(rows).round(3).to_string())

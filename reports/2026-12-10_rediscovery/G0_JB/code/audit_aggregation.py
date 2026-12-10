"""G0-JB continuation: rescore raw receiver intervals and summarize recovery coverage."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


KEYS = ["cell", "exp", "direction"]
COUNTERS = {
    "jitter_buffer_delay": "jb",
    "jitter_buffer_target_delay": "target",
    "jitter_buffer_minimum_delay": "minimum",
}
EMITTED = "jitter_buffer_emitted_count"


def audit_samples(root, reference):
    streams = pd.read_csv(reference / "sessions.csv", dtype={"exp": str})
    rows = []
    for stream in streams.itertuples():
        path = root / stream.cell / f"data_exp{stream.exp}"
        files = sorted(path.glob(f"*-in-rtp-{stream.receiver}.csv"))
        row = {k: getattr(stream, k) for k in KEYS}
        assert len(files) == (stream.status == "ok")
        if not files:
            rows.append(dict(row, status=stream.status))
            continue
        raw = pd.read_csv(files[0], index_col=False,
                          usecols=["kind", "timestamp", "ssrc", EMITTED, *COUNTERS])
        v = raw.loc[raw.kind.eq("video")].sort_values("timestamp", kind="stable")
        assert v.ssrc.nunique() == 1
        v = v.drop_duplicates("timestamp", keep="last")
        start = v.timestamp.iloc[0] + 30_000
        end = start + int((v.timestamp.iloc[-1] - start) // 1000) * 1000
        elapsed = v.timestamp.diff()
        inside = v.timestamp.shift().ge(start) & v.timestamp.lt(end)
        delta = v[[EMITTED, *COUNTERS]].diff().loc[inside & elapsed.between(1, 2000)]
        valid = delta[EMITTED].gt(0)
        row.update(status=stream.status, intervals=len(delta), sample_n=int(valid.sum()))
        for counter, name in COUNTERS.items():
            values = 1000 * delta.loc[valid, counter].where(delta[counter].ge(0)) / delta.loc[valid, EMITTED]
            for q, value in values.quantile([0.25, 0.5, 0.75, 0.9]).items():
                row[f"{name}_p{int(100*q)}_ms"] = value
            row[f"{name}_negative_deltas"] = int(delta[counter].lt(0).sum())
        jb = 1000 * delta.loc[valid, "jitter_buffer_delay"] / delta.loc[valid, EMITTED]
        total_time = elapsed.loc[jb[jb.ge(0)].index].sum() / 1000
        above_time = elapsed.loc[jb[jb.gt(120)].index].sum() / 1000
        row.update(sample_time_s=total_time, fallback_gt150_time_s=above_time)
        rows.append(row)
    return pd.DataFrame(rows)


def summarize_recovery(events):
    rows = []
    for (cell, margin), group in events.groupby(["cell", "margin_ms"], sort=False):
        jitter = group.jitter_recovery_s
        jb = group.jb_recovery_s
        rose = group.jb_rise.eq(True)
        at_risk = rose & jitter.notna()
        paired = group.jb_minus_jitter_s
        # A three-bin run starting at the jitter recovery point would have been
        # detectable in these censored JB events. Its absence proves a positive lag.
        proved_late = at_risk & jb.isna() & group.jb_observed_s.ge(jitter + 3)
        no_pair = at_risk & jb.isna()
        rows.append(dict(
            cell=cell, margin_ms=margin, events=len(group), jitter_returned=int(jitter.count()),
            jitter_median_s=jitter.median(), jb_raised=int(rose.sum()),
            jb_raise_unknown=int(group.jb_rise.isna().sum()), jb_returned=int(jb.count()),
            both_returned=int(paired.count()), jitter_paired_median_s=jitter[paired.notna()].median(),
            jb_paired_median_s=jb[paired.notna()].median(), lag_p25_s=paired.quantile(.25),
            lag_median_s=paired.median(), lag_p75_s=paired.quantile(.75),
            paired_positive=int(paired.gt(0).sum()), paired_equal=int(paired.eq(0).sum()),
            paired_negative=int(paired.lt(0).sum()),
            raised_with_jitter_return=int(at_risk.sum()), jb_censored=int(no_pair.sum()),
            censored_positive_lower_bound=int(proved_late.sum()),
        ))
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()

    samples = audit_samples(args.root, args.reference)
    assert len(samples) == 38 and samples.status.eq("ok").sum() == 37
    assert not samples.duplicated(KEYS).any()
    session = samples.dropna(subset=["jb_p50_ms"])
    cells = session.groupby(["cell", "exp"]).jb_p50_ms.median().groupby("cell").median()
    fallback = session.groupby("cell")[["sample_time_s", "fallback_gt150_time_s"]].sum()
    fallback["fallback_gt150_pct"] = 100 * fallback.fallback_gt150_time_s / fallback.sample_time_s
    fallback["call_sample_jb_p50_ms"] = cells
    commercial = fallback.loc[fallback.index.str.startswith("T-Mobile")]
    assert commercial.call_sample_jb_p50_ms.ge(80).all()
    assert commercial.fallback_gt150_pct.ge(10).all()

    events = pd.read_csv(args.reference / "recovery.csv", dtype={"exp": str})
    summary = summarize_recovery(events)
    assert summary.events.sum() == len(events)
    assert summary.jb_censored.ge(summary.censored_positive_lower_bound).all()
    for name, data in (("sample_intervals", samples), ("sample_gate_sensitivity", fallback.reset_index()),
                       ("recovery_summary", summary)):
        data.to_csv(args.out / f"{name}.csv", index=False, float_format="%.12g")
    print(f"PASS {len(session)} receiver streams rescored from raw CSV, {int(samples.sample_n.sum())} intervals")
    print(fallback.to_string())
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()

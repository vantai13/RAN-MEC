"""Codex, 10/12/2026. Independent read-only G0-P audit and source-two proxy."""
import argparse
from collections import Counter
import json
from pathlib import Path

import numpy as np
import pandas as pd


def raw_case_check(directory, peer, direction, offset, selected):
    gcc_path, = directory.glob(f"*-gcc-{peer}.csv")
    gcc = pd.read_csv(gcc_path, index_col=False, low_memory=False)
    target = gcc.loc[gcc.component == "network_controller",
                     ["timestamp_ms", "pushback_target_rate_bps"]].dropna()
    target = target.sort_values("timestamp_ms", kind="stable").reset_index(drop=True)
    target_time = target.timestamp_ms.to_numpy()
    target_bps = target.pushback_target_rate_bps.to_numpy()

    rtp_path, = directory.glob(f"*-out-rtp-{peer}.csv")
    rtp = pd.read_csv(rtp_path, usecols=["ssrc", "kind"], index_col=False)
    ssrc = rtp.loc[rtp.kind == "video", "ssrc"].dropna().astype("int64")
    join_path, = directory.glob(f"*-join-pkts-{direction}.csv")
    clock = "ue" if direction == "up" else "core"
    seconds, microseconds = f"ts_s_{clock}", f"ts_us_{clock}"
    joined = pd.read_csv(join_path, usecols=[seconds, microseconds, "rtp_ssrc", "owd_ms"])
    joined = joined[joined.rtp_ssrc.isin(ssrc)]
    packet_time = joined[seconds] * 1000.0 + joined[microseconds] / 1000.0 - offset
    ordered = np.argsort(packet_time, kind="stable")
    packet_time = packet_time.to_numpy()[ordered]
    raw_delay = joined.owd_ms.to_numpy()[ordered]
    packet_index = pd.to_datetime(packet_time, unit="ms")
    smooth_delay = pd.Series(raw_delay, index=packet_index).rolling("200ms").median().to_numpy()

    grid = np.arange(packet_time[0], packet_time[-1], 50)
    previous_packet = np.searchsorted(packet_time, grid, side="right") - 1
    grid_delay = smooth_delay[previous_packet]
    grid_delay[grid - packet_time[previous_packet] > 200] = np.nan
    checked = []
    for row in selected.itertuples():
        start = row.t0
        ref = float(target_bps[(target_time >= start - 5000) & (target_time < start)].mean())
        dip = target[(target.timestamp_ms >= start) & (target.timestamp_ms <= start + 2000)
                     & (target.pushback_target_rate_bps < 0.9 * ref)]
        censor = False
        duration = 0.0
        if not dip.empty:
            future = target.iloc[dip.index[0] + 1:]
            future = future[future.pushback_target_rate_bps >= 0.9 * ref]
            censor = future.empty
            end = target_time[-1] if censor else future.timestamp_ms.iloc[0]
            duration = end - start
        before = raw_delay[(packet_time >= start - 10000) & (packet_time < start)]
        limit = np.median(before) + 20.0
        at_start = np.searchsorted(grid, start, side="left")
        end = next((grid[k] for k in range(at_start, len(grid)-20)
                    if np.all(grid_delay[k:k + 21] < limit)), None)
        immediate_elevated = bool(grid_delay[at_start] >= limit)
        crossing = end - start if end is not None else None
        if (not np.isclose(ref, row.ref_bps) or censor != row.censored
                or duration != row.t_app_ms or crossing is None
                or not np.isclose(crossing, row.t_net_owd_ms)):
            raise AssertionError((row.exp, row.direction, start, ref, duration, crossing))
        checked.append((immediate_elevated, row.ratio))
    return checked


def domino_analysis(premise, data):
    runs = premise / "results" / "run1"
    episodes = pd.read_csv(runs / "episodes.csv", dtype={"exp": str})
    sessions = pd.read_csv(runs / "sessions.csv", dtype={"exp": str})
    summary = json.loads((runs / "summary.json").read_text())
    result = {}
    for cell in ("T-Mobile_15MHz", "T-Mobile_100MHz"):
        cell_episodes = episodes[episodes.cell == cell]
        main = cell_episodes[cell_episodes.variant == "main"]
        eligible = main[main.t_net_owd_status == "ok"].copy()
        eligible["ratio"] = eligible.t_app_ms / eligible.t_net_owd_ms.clip(lower=1000)
        ratio = float(eligible.ratio.median())
        assert np.isclose(ratio, summary["cells"][f"main|{cell}|all"]["median_ratio_all"])
        assert len(eligible) == summary["cells"][f"main|{cell}|all"]["n_ep"]
        checked = []
        for (exp, peer, direction), selected in eligible.groupby(["exp", "peer", "direction"]):
            sess = sessions[(sessions.cell == cell) & (sessions.exp == exp) & (sessions.peer == peer)].iloc[0]
            checked.extend(raw_case_check(data / cell / f"data_exp{exp}", peer,
                                          direction, sess.align_off_ms, selected))
        status = Counter(main.t_net_owd_status.dropna())
        elevated_ratios = [ratio for elevated, ratio in checked if elevated]
        result[cell] = {
            "raw_checks": len(checked),
            "above_owd_limit_at_first_grid": len(elevated_ratios),
            "median_ratio_if_owd_elevated_at_first_grid": float(np.median(elevated_ratios)),
            "by_direction": eligible.direction.value_counts().to_dict(),
            "by_session": eligible.exp.value_counts().to_dict(),
            "aligned_sessions": sorted(sessions.loc[(sessions.cell == cell) & (sessions.align_corr >= 0.5), "exp"].unique()),
            "owd_status_counts": status,
            "candidates_with_owd_below_floor": int((eligible.t_net_owd_ms < 1000).sum()),
            "median_ratio": ratio,
            "merged_trigger_kind": {
                direction: values.kind.value_counts().to_dict()
                for direction, values in eligible.groupby("direction")
            },
            "proxy_t_app_over_30s": int((eligible.t_app_ms > 30_000).sum()),
            "proxy_t_app_at_most_1s": int((eligible.t_app_ms <= 1000).sum()),
            "drop_one_session_median_ratio": {
                exp: float(eligible.loc[eligible.exp != exp, "ratio"].median())
                for exp in eligible.exp.unique() if eligible.exp.nunique() >= 2
            },
        }
    return result


def rnti_overlap(premise, data):
    """Temporal association only: first observed grant of each subsequent test-UE RNTI."""
    directory = data / "T-Mobile_15MHz" / "data_exp0417"
    rntis = {int(value) for value in (directory / "rnti.txt").read_text().replace(",", " ").split()}
    dci = pd.read_csv(directory / "dcilog.csv", usecols=["timestamp", "rnti", "dci_format"])
    grants = dci[dci.rnti.isin(rntis) & dci.dci_format.isin(["0_1", "1_1"])]
    first = grants.groupby("rnti").timestamp.min().sort_values().to_numpy()[1:]
    sessions = pd.read_csv(premise / "results" / "run1" / "sessions.csv", dtype={"exp": str})
    episodes = pd.read_csv(premise / "results" / "run1" / "episodes.csv", dtype={"exp": str})
    session_rows = sessions[(sessions.cell == "T-Mobile_15MHz") & (sessions.exp == "0417")]
    selected = episodes[(episodes.cell == "T-Mobile_15MHz") & (episodes.exp == "0417")
                        & (episodes.variant == "main") & (episodes.t_net_owd_status == "ok")]
    earliest = selected.merge(session_rows[["peer", "align_off_ms"]], on="peer", validate="many_to_one")
    distances = np.min(np.abs((earliest.t0.to_numpy()[:, None] + earliest.align_off_ms.to_numpy()[:, None])
                              / 1000.0 - first[None, :]), axis=1)
    return {"subsequent_first_rnti_grants": len(first), "episodes": len(earliest),
            "within_1_s": int((distances <= 1).sum()), "within_2_s": int((distances <= 2).sum())}


def capacity_arithmetic(premise):
    shadow = pd.read_csv(premise / "results" / "capacity" / "shadow_by_session.csv")
    original = json.loads((premise / "results" / "capacity" / "shadow_summary.json").read_text())
    out = {}
    for haircut, rows in shadow.groupby("haircut"):
        fraction = float(rows.shadow_s.sum() / rows.dur_s.sum())
        assert np.isclose(fraction, original[f"haircut_{haircut}"]["shadow_frac_cell"])
        out[str(haircut)] = {
            "fraction": fraction,
            "by_direction": {direction: float(values.shadow_s.sum() / values.dur_s.sum())
                             for direction, values in rows.groupby("direction")},
            "seconds_joined": float(rows.dur_s.sum()),
        }
    return out


HARQ = "PCC TB0 UL HARQ NACK Total ReTx"
VMAF = "Average VMAF"
SENT = "APP Throughput UL(kbit/s)"


def measurements_lithuania(source):
    library = pd.read_csv(source, usecols=["Folder Name", "Interval", HARQ, VMAF, SENT])
    out = []
    # One transient excursion per separated onset. Network proxy is LTE PCC HARQ
    # counts per second, normalized to the monitoring interval and the prior window.
    for name, group in library.groupby("Folder Name"):
        trace = group.set_index("Interval").sort_index()
        if trace.index.has_duplicates:
            raise ValueError("Repeated bins in session")
        threshold = trace[HARQ].quantile(0.9)
        prior_event = -100
        for t, count in trace[HARQ].items():
            if count <= 0 or count < threshold or t - prior_event < 10:
                continue
            b = trace.reindex(range(t - 5, t))
            a = trace.reindex(range(t, t + 6))
            if b.isna().any().any() or a.isna().any().any():
                continue
            harq_ref = float(b[HARQ].median())
            if count <= harq_ref or trace[HARQ].get(t - 1, count) >= threshold:
                continue
            prior_event = t
            radio_quiet = next((i for i in range(t+1, t+5) if a[HARQ][i] <= harq_ref
                                and a[HARQ][i+1] <= harq_ref), None)
            record = {"run": name, "bin": int(t),
                      "first_two_quiet_harq_bins_s": radio_quiet - t if radio_quiet else None}
            for metric, column, zero_margin in (("vmaf", VMAF, 5), ("throughput", SENT, None)):
                baseline = float(b[column].median())
                floor = baseline - zero_margin if zero_margin else 0.8 * baseline
                dipped = a.index[(a.index <= t+2) & (a[column] < floor)]
                dip = int(dipped[0]) if len(dipped) else None
                recover = next((i for i in range(dip+1, t+6) if a[column][i] >= floor), None) if dip is not None else None
                record[f"{metric}_dip_s"] = dip - t if dip is not None else None
                record[f"{metric}_recovered_s"] = recover - t if recover is not None else None
            out.append(record)
    table = pd.DataFrame(out)
    stats = {"rows": len(library), "sessions": int(library["Folder Name"].nunique()),
             "event_count": len(table), "event_sessions": int(table["run"].nunique())}
    for metric in ("vmaf", "throughput"):
        quiet = table[table["first_two_quiet_harq_bins_s"].notna()]
        dips = quiet[quiet[f"{metric}_dip_s"].notna()]
        recovered = dips[dips[f"{metric}_recovered_s"].notna()]
        late = recovered[f"{metric}_recovered_s"] > recovered["first_two_quiet_harq_bins_s"]
        silence = (~dips[f"{metric}_recovered_s"].notna()) & (dips["first_two_quiet_harq_bins_s"] < 5)
        stats[metric] = {"quiet_after_burst": len(quiet), "dip_and_quiet": len(dips),
                         "dip_and_recover": len(recovered), "recovered_later": int(late.sum()),
                         "quiet_but_still_dipped_at_5_s": int(silence.sum())}
    return stats, table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset_dir", type=Path)
    args = parser.parse_args()
    audit = Path(__file__).parent
    source = args.dataset_dir
    lithuania, events = measurements_lithuania(source / "RealTime_Uplink_4G5G" / "webrtc_aggregated.csv")
    result = {"domino": domino_analysis(audit.parent, source / "G0P_Domino_PDC"),
              "shadow_arithmetic": capacity_arithmetic(audit.parent),
              "rnti_overlap_proxy": rnti_overlap(audit.parent, source / "G0P_Domino_PDC"),
              "lithuania_proxy": lithuania}
    events.to_csv(audit / "lithuania_proxy_events.csv", index=False)
    (audit / "audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

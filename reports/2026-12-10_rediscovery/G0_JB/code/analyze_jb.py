"""G0-JB analysis of the public Domino PDC traces. Run with python3 -I."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

sys.dont_write_bytecode = True
amp_path = Path(__file__).resolve().parents[2] / "G0/P_premise/code/analyze_amp.py"
spec = spec_from_file_location("analyze_amp", amp_path)
amp = module_from_spec(spec)
spec.loader.exec_module(amp)

COUNTERS = [
    "jitter_buffer_emitted_count", "jitter_buffer_delay",
    "jitter_buffer_target_delay", "jitter_buffer_minimum_delay",
    "total_processing_delay", "frames_decoded", "total_inter_frame_delay",
    "total_squared_inter_frame_delay", "frames_dropped", "freeze_count",
    "total_freezes_duration",
]
QB = (25, 50, 75, 90)
CUTS = (0, 25, 50, 100)


def ratio(numerator, denominator):
    return numerator / denominator.where(denominator > 0)


def stats_seconds(video):
    video = video.sort_values("timestamp", kind="stable").drop_duplicates("timestamp", keep="last")
    start = float(video.timestamp.iloc[0]) + amp.WARMUP_MS
    end = float(video.timestamp.iloc[-1])
    index = pd.RangeIndex(max(0, int((end - start) // 1000)), name="second")
    delta = video[COUNTERS].diff()
    valid = (video.timestamp.shift() >= start) & video.timestamp.diff().between(1, 2000)
    delta = delta.where(delta >= 0).loc[valid].copy()
    delta.index = np.floor((video.timestamp[valid] - start) / 1000).astype(int)
    d = delta.groupby(level=0).sum(min_count=1).reindex(index)
    emitted = d.jitter_buffer_emitted_count
    decoded = d.frames_decoded
    d["jb_ms"] = 1000 * ratio(d.jitter_buffer_delay, emitted)
    d["target_ms"] = 1000 * ratio(d.jitter_buffer_target_delay, emitted)
    d["minimum_ms"] = 1000 * ratio(d.jitter_buffer_minimum_delay, emitted)
    d["proc_ms"] = 1000 * ratio(d.total_processing_delay, decoded)
    # Domino logs these counters from decoder callbacks, with no exported render count.
    d["interframe_mean_ms"] = 1000 * ratio(d.total_inter_frame_delay, decoded)
    second_moment_ms2 = 1e6 * ratio(d.total_squared_inter_frame_delay, decoded)
    var = second_moment_ms2 - d.interframe_mean_ms.pow(2)
    d["interframe_bad_moment"] = var < -1
    d["interframe_sd_ms"] = np.sqrt(var.where(var >= -1).clip(lower=0))
    d["owd_ms"] = np.nan
    d["frame_p95_ms"] = np.nan
    d["frame_count"] = np.nan
    return start, d


def quantiles(row, label, values, percentiles=QB):
    valid = pd.Series(values).dropna()
    for p in percentiles:
        row[f"{label}_p{p}"] = float(valid.quantile(p / 100)) if len(valid) else np.nan


def join_packets(path):
    cols = ["ts_s_ue", "ts_us_ue", "ts_s_core", "ts_us_core",
            "rtp_ssrc", "rtp_seq", "rtp_ts", "owd_ms", "frame_len"]
    p = pd.read_csv(path, index_col=False, usecols=cols)
    p["ue"] = p.ts_s_ue * 1000.0 + p.ts_us_ue / 1000.0
    p["core"] = p.ts_s_core * 1000.0 + p.ts_us_core / 1000.0
    return p.dropna(subset=["rtp_ssrc", "rtp_seq", "rtp_ts", "owd_ms", "ue", "core"])


def map_stream(video, outgoing, joins, direction):
    expected = set(outgoing.ssrc) if outgoing is not None else set()
    if expected and expected != set(video.ssrc):
        return "ssrc_mismatch"
    if direction in joins:
        target = set(video.ssrc)
        wrong = "UL" if direction == "DL" else "DL"
        if target.isdisjoint(joins[direction].rtp_ssrc) or (
            wrong in joins and not target.isdisjoint(joins[wrong].rtp_ssrc)
        ):
            return "ssrc_mismatch"
        return "opposite_out_and_join" if expected else "join"
    return "opposite_out_ssrc" if expected else "peer_convention_only"


def clock(stats, packets, tap):
    if stats is None or len(stats) < 2:
        return None, np.nan
    packets = packets.sort_values(tap, kind="stable")
    return amp.align(stats, packets[tap].to_numpy(), packets.frame_len.to_numpy())


def group_frames(packets, tx, rx):
    # Sort by sender time, unwrap the 16-bit packet sequence, and keep only first receipt.
    p = packets.sort_values([tx, rx], kind="stable").copy()
    p["seq"] = np.rint(np.unwrap(p.rtp_seq.to_numpy() * (2 * np.pi / 65536))
                        * (65536 / (2 * np.pi))).astype(np.int64)
    p = p.sort_values(rx, kind="stable").drop_duplicates("seq")
    f = p.groupby("rtp_ts", sort=False).agg(
        seq_min=("seq", "min"), seq_max=("seq", "max"), n=("seq", "size"),
        tx_first=(tx, "min"), rx_first=(rx, "min"), rx_last=(rx, "max"),
    ).sort_values("seq_min")
    # No RTP marker or original RTX sequence in the joined CSV. Require all internal
    # packet sequence numbers and contiguous boundaries with the preceding and next frames.
    contiguous = (
        (f.seq_max - f.seq_min + 1 == f.n)
        & (f.seq_min - f.seq_max.shift() == 1)
        & (f.seq_min.shift(-1) - f.seq_max == 1)
    )
    return f[contiguous].copy(), len(f)


def frame_timing(frames, d, start, rx_offset):
    f = frames.copy()
    f["second"] = np.floor((f.rx_last - rx_offset - start) / 1000).astype(int)
    f = f[f.second.isin(d.index)].copy()
    first_transit = f.rx_first - f.tx_first
    f["excess_ms"] = np.maximum(
        f.rx_last - f.rx_first, f.rx_last - f.tx_first - first_transit.median()
    )
    enough = f.groupby("second").excess_ms.agg(
        n="count", p95=lambda x: x.quantile(0.95)
    )
    d["frame_count"] = enough.n
    d["frame_p95_ms"] = enough.p95.where(enough.n >= 5)
    return f


def replay(f, d):
    # Analytic frozen-arrival calculation with an observed reference deadline.
    # This assumes a one-to-one deadline shift, independently of the browser API.
    matched = f.merge(d[["target_ms"]], left_on="second", right_index=True)
    matched = matched[matched.target_ms.notna()]
    if matched.empty:
        return []
    reference = float(d.loc[matched.second.unique(), "target_ms"].median())
    base_late = matched.excess_ms > reference
    rows = []
    for cut in CUTS:
        deadline = max(0, reference - cut)
        late = matched.excess_ms > deadline
        rows.append(dict(cut_ms=cut, baseline_target_ms=reference, deadline_ms=deadline,
                         frame_n=len(matched), baseline_late=int(base_late.sum()),
                         late=int(late.sum()), added_late=int((late & ~base_late).sum())))
    return rows


def recovery(d, margin):
    jitter = d.frame_p95_ms.to_numpy()
    jb = d.jb_ms.to_numpy()
    peaks = []
    i = 10
    while i < len(jitter):
        base_window = jitter[i - 10:i]
        if np.isfinite(base_window).sum() < 8 or not np.isfinite(jitter[i - 3:i + 1]).all():
            i += 1
            continue
        base_jitter = float(np.nanmedian(base_window))
        if (jitter[i] <= base_jitter + margin
                or np.any(jitter[i - 3:i] > base_jitter + margin / 2)):
            i += 1
            continue
        j = i + 1
        while j < len(jitter) and np.isfinite(jitter[j]):
            window = jitter[j:j + 3]
            if len(window) == 3 and np.all(window <= base_jitter + margin / 2):
                break
            j += 1
        recovered = j + 3 <= len(jitter) and np.all(jitter[j:j + 3] <= base_jitter + margin / 2)
        peaks.append((i, j, recovered, base_jitter))
        i = j + 3 if recovered else max(i + 1, j + 1)

    events = []
    for position, (onset, j, recovered, base_jitter) in enumerate(peaks):
        end = peaks[position + 1][0] if position + 1 < len(peaks) else len(jitter)
        if not recovered:
            end = j
        else:
            missing = np.flatnonzero(~np.isfinite(jitter[j:end]))
            if len(missing):
                end = j + missing[0]
        baseline = jb[onset - 10:onset]
        base_jb = float(np.nanmedian(baseline)) if np.isfinite(baseline).sum() >= 8 else np.nan
        missing_jb = np.flatnonzero(~np.isfinite(jb[onset:end]))
        if len(missing_jb):
            end = onset + missing_jb[0]
        rise = np.flatnonzero(jb[onset:min(j + 3, end)] > base_jb + 10)
        jb_recovery = None
        if len(rise):
            for k in range(onset + int(rise[0]) + 1, end - 2):
                if np.all(jb[k:k + 3] <= base_jb + 10):
                    jb_recovery = k
                    break
        events.append(dict(
            margin_ms=margin, onset_s=onset, jitter_base_ms=base_jitter,
            jitter_peak_ms=float(np.max(jitter[onset:j])), jb_base_ms=base_jb,
            jitter_recovery_s=(j - onset) if recovered else np.nan,
            jitter_observed_s=j - onset,
            jb_rise=(bool(len(rise)) if np.isfinite(base_jb) and end >= j else None),
            jb_recovery_s=(jb_recovery - onset) if jb_recovery is not None else np.nan,
            jb_observed_s=end - onset,
            jb_minus_jitter_s=(jb_recovery - j) if recovered and jb_recovery is not None else np.nan,
        ))
    return events


def timed_metrics(row, d):
    for metric in ("jb_ms", "target_ms", "minimum_ms", "proc_ms", "interframe_mean_ms",
                   "interframe_sd_ms", "e2e_gate_ms", "e2e_owd_ms", "e2e_no_overlap_ms",
                   "e2e_fallback_ms", "frame_p95_ms", "jb_minus_frame_p95_ms",
                   "target_minus_minimum_ms"):
        quantiles(row, metric, d[metric])
    row["seconds"] = len(d)
    row["jb_s"] = int(d.jb_ms.notna().sum())
    row["owd_s"] = int(d.owd_ms.notna().sum())
    row["frame_s"] = int(d.frame_p95_ms.notna().sum())
    row["jb_gt_frame_p95_s"] = int((d.jb_minus_frame_p95_ms > 0).sum())
    row["jb_and_frame_s"] = int(d.jb_minus_frame_p95_ms.notna().sum())
    row["bad_interframe_s"] = int(d.interframe_bad_moment.sum())
    row["proc_lt_jb_s"] = int((d.proc_ms + 1 < d.jb_ms).sum())
    for metric in ("frames_decoded", "frames_dropped", "freeze_count", "total_freezes_duration"):
        row[metric] = d[metric].sum(min_count=1)
    for metric in ("e2e_gate", "e2e_owd", "e2e_no_overlap", "e2e_fallback"):
        v = d[f"{metric}_ms"].dropna()
        row[f"{metric}_s"] = len(v)
        row[f"{metric}_gt150_s"] = int((v > 150).sum())
        row[f"{metric}_gt150_pct"] = 100 * (v > 150).mean() if len(v) else np.nan


def analyze(root, out):
    sessions, seconds, escapes, events = [], [], [], []
    for cell in amp.CELLS:
        for directory in sorted((root / cell).glob("data_exp*")):
            exp = directory.name.removeprefix("data_exp")
            paths = amp.load_session(str(directory))
            joins = {direction: join_packets(paths[key]) for direction, key in
                     (("UL", "up"), ("DL", "down")) if paths[key]}
            for peer, direction in ((1, "UL"), (2, "DL")):
                keys = dict(cell=cell, exp=exp, direction=direction, receiver=peer)
                row = dict(keys)
                sessions.append(row)
                path = amp.one(str(directory / f"*-in-rtp-{peer}.csv"))
                if path is None:
                    row["status"] = "missing_in_rtp"
                    print(cell, exp, direction, row["status"], flush=True)
                    continue
                video = amp.read(path).query("kind == 'video'").copy()
                path_out = paths[f"out{3 - peer}"]
                outgoing = amp.read(path_out).query("kind == 'video'") if path_out else None
                if video.empty or video.ssrc.nunique() != 1:
                    raise ValueError(f"Expected one primary video SSRC: {cell} {exp} {direction}")
                row["mapping"] = map_stream(video, outgoing, joins, direction)
                if row["mapping"] == "ssrc_mismatch":
                    raise ValueError(f"Inconsistent video SSRC: {cell} {exp} {direction}")
                start, d = stats_seconds(video)
                row["status"] = "ok"
                row["owd_status"] = "no_packet_join"
                if direction in joins:
                    all_video = set(video.ssrc) | set(video.rtx_ssrc.dropna())
                    p = joins[direction][joins[direction].rtp_ssrc.isin(all_video)]
                    tx, rx = ("ue", "core") if direction == "UL" else ("core", "ue")
                    _, row["tx_align_corr"] = clock(outgoing, p, tx)
                    rx_stats = video.rename(columns={"bytes_received": "bytes_sent",
                                                    "packets_received": "packets_sent"})
                    offset, row["rx_align_corr"] = clock(rx_stats, p, rx)
                    row["owd_status"] = "receiver_alignment_failed"
                    if offset is not None and row["rx_align_corr"] >= 0.5:
                        row["owd_status"] = "aligned"
                        row["rx_offset_ms"] = offset
                        packet_seconds = np.floor((p[rx] - offset - start) / 1000).astype(int)
                        first_bin, last_bin = packet_seconds.min(), packet_seconds.max()
                        full = packet_seconds.between(first_bin + 1, last_bin - 1)
                        d["owd_ms"] = p.loc[full, "owd_ms"].groupby(packet_seconds[full]).median()
                        frame_p = p[p.rtp_ssrc.isin(video.ssrc)]
                        joined_frames, row["primary_packet_frame_groups"] = group_frames(frame_p, tx, rx)
                        row["contiguous_frame_groups"] = len(joined_frames)
                        f = frame_timing(joined_frames, d, start, offset)
                        row["frames_for_jitter"] = len(f)
                        quantiles(row, "frame_excess_ms", f.excess_ms, (50, 90, 95, 99))
                        escapes.extend(dict(keys, **x) for x in replay(f, d))
                        for margin in (20, 40):
                            events.extend(dict(keys, **x) for x in recovery(d, margin))
                d["jb_minus_frame_p95_ms"] = d.jb_ms - d.frame_p95_ms
                d["target_minus_minimum_ms"] = d.target_ms - d.minimum_ms
                d["e2e_owd_ms"] = d.owd_ms + d.jb_ms + d.proc_ms
                d["e2e_no_overlap_ms"] = d.owd_ms + d.proc_ms
                d["e2e_fallback_ms"] = d.jb_ms + 30
                # Fallback applies to the uncovered seconds, without replacing observed OWD.
                d["e2e_gate_ms"] = d.e2e_owd_ms.where(d.owd_ms.notna(), d.e2e_fallback_ms)
                timed_metrics(row, d)
                seconds.append(d.reset_index().assign(**keys))
                print(cell, exp, direction, row["mapping"], row["owd_status"],
                      f"JB seconds {row['jb_s']}/{row['seconds']}",
                      f"OWD seconds {row['owd_s']}", flush=True)

    s = pd.DataFrame(sessions)
    t = pd.concat(seconds, ignore_index=True)
    e = pd.DataFrame(escapes)
    r = pd.DataFrame(events)
    cells = summarize(s, t)
    directional_gates = cells[cells.cell.str.startswith("T-Mobile") & (cells.direction != "both")]
    pooled_gates = cells[cells.cell.str.startswith("T-Mobile") & (cells.direction == "both")]
    decision = {
        "commercial_cells": pooled_gates.cell.tolist(),
        "drop_locked_pooled": bool(pooled_gates.drop_cell.all()),
        "drop_locked_by_direction": {
            direction: bool(part.drop_cell.all())
            for direction, part in directional_gates.groupby("direction")
        },
        "frames_in_escape_per_cut": int(e[e.cut_ms == 0].frame_n.sum()),
        "numpy": np.__version__, "pandas": pd.__version__,
        "warmup_ms": amp.WARMUP_MS,
    }
    out.mkdir(parents=True, exist_ok=True)
    for name, data in (("sessions", s), ("seconds", t), ("cells", cells),
                       ("escape", e), ("recovery", r)):
        data.to_csv(out / f"{name}.csv", index=False, float_format="%.12g")
    (out / "summary.json").write_text(json.dumps(decision, indent=2) + "\n")
    print(json.dumps(decision, indent=2), flush=True)


def summarize(s, t):
    summary = []
    for cell, sessions in s.groupby("cell", sort=False):
        for direction in ("both", "DL", "UL"):
            all_seconds = t.cell == cell
            stream_sessions = sessions
            if direction != "both":
                all_seconds &= t.direction == direction
                stream_sessions = sessions[sessions.direction == direction]
            d = t[all_seconds]
            # Put the two directions of a call on equal footing for the session median.
            per_call = stream_sessions.groupby("exp").jb_ms_p50.median().dropna()
            row = dict(cell=cell, direction=direction, calls=len(per_call),
                       direction_sessions=int(stream_sessions.jb_ms_p50.notna().sum()),
                       call_jb_median_ms=per_call.median(),
                       min_session_jb_p50_ms=stream_sessions.jb_ms_p50.min(),
                       max_session_jb_p50_ms=stream_sessions.jb_ms_p50.max())
            timed_metrics(row, d)
            row["drop_cell"] = bool(row["call_jb_median_ms"] < 80 or
                                    row["e2e_gate_gt150_pct"] < 10)
            summary.append(row)
    return pd.DataFrame(summary)


def self_test():
    clock_ms = np.arange(0, 32750, 250)
    f = pd.DataFrame({col: np.zeros(len(clock_ms)) for col in COUNTERS})
    f["timestamp"] = clock_ms
    f["jitter_buffer_emitted_count"] = f.frames_decoded = clock_ms / 250
    f["jitter_buffer_delay"] = 0.2 * f.jitter_buffer_emitted_count
    f["total_processing_delay"] = 0.21 * f.frames_decoded
    _, bins = stats_seconds(f)
    np.testing.assert_allclose(bins.jb_ms, 200)
    np.testing.assert_allclose(bins.proc_ms, 210)
    p = pd.DataFrame({"rtp_seq": [65534, 65535, 0, 1, 2, 3], "rtp_ts": [1, 1, 2, 2, 3, 3],
                      "tx": range(6), "rx": range(10, 16)})
    contiguous, total = group_frames(p, "tx", "rx")
    assert total == 3 and contiguous.index.tolist() == [2]
    f = pd.DataFrame({"second": [0, 0, 0], "excess_ms": [40, 80, 120]})
    rows = replay(f, pd.DataFrame({"target_ms": [100]}))
    assert [r["late"] for r in rows] == [1, 2, 2, 3]
    d = pd.DataFrame({"frame_p95_ms": [10] * 10 + [40, 40] + [10] * 10,
                      "jb_ms": [100] * 10 + [140] * 5 + [100] * 7})
    event, = recovery(d, 20)
    assert (event["jitter_recovery_s"], event["jb_recovery_s"], event["jb_minus_jitter_s"]) == (2, 5, 3)
    print("PASS analytic fixtures for units, warmup, RTP wrap, deadline, and recovery")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path, nargs="?")
    parser.add_argument("out", type=Path, nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        if not args.root or not args.out:
            parser.error("provide the dataset root and the output directory")
        analyze(args.root, args.out)

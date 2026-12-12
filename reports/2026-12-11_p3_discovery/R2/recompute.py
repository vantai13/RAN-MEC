"""Independent R2 checks for Doan Van Tai, 2026-12-11, brief R2_review_D2.md."""

from collections import Counter, defaultdict
import csv
from datetime import datetime
import gzip
import json
from pathlib import Path
import zipfile
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd


D2 = Path.home() / "papers/r2/p3disc/D2"
DATA = Path.home() / "papers/r2/rediscovery/datasets"
PDC = DATA / "G0P_Domino_PDC"
COMMERCIAL = ("T-Mobile_15MHz", "T-Mobile_100MHz")
METRICS = {
    "owd_ms": (20, "packet"),
    "frame_delay_ms": (20, "packet"),
    "jb_ms": (30, "receiver"),
    "gcc_mbps": (-0.2, "sender"),
    "send_mbps": (-0.2, "sender"),
    "fps": (-0.2, "receiver"),
}
SEED = 20261211


def say(*parts):
    print(*parts, flush=True)


def bootstrap(groups, other=None, paired=False):
    """Resample sessions and compute a difference of pooled bin/event means."""
    def mean(group, indices):
        sample = np.asarray(group)[indices]
        return sample[..., 0].sum(axis=-1) / sample[..., 1].sum(axis=-1)

    rng = np.random.default_rng(SEED)
    draws = rng.choice(len(groups), (1000, len(groups)))
    point = mean(groups, np.arange(len(groups)))
    distribution = mean(groups, draws)
    if other is not None:
        other_draws = draws if paired else rng.choice(len(other), (1000, len(other)))
        point -= mean(other, np.arange(len(other)))
        distribution -= mean(other, other_draws)
    return float(point), np.quantile(distribution, [0.025, 0.975]).tolist()


def median_ci(groups):
    rng = np.random.default_rng(SEED)
    values = [np.median(np.concatenate([groups[i] for i in draw]))
              for draw in rng.choice(len(groups), (1000, len(groups)))]
    return np.median(np.concatenate(groups)), np.quantile(values, [0.025, 0.975])


def totals(values):
    return float(np.sum(values)), len(values)


def show_comparison():
    table = pd.read_csv(D2 / "raw/summary/seconds.csv.gz", dtype={"session": str})
    selection = table.query("direction == 'DL' and platform == 'GCP' and video == '15min'")
    selection = selection[selection.cell.isin(COMMERCIAL)]
    for field in ("owd_ms", "fps"):
        groups = []
        for cell in COMMERCIAL:
            side = selection.loc[selection.cell == cell].groupby("session", sort=True)[field]
            series = [x.dropna().to_numpy() for _, x in side]
            details = [(session, len(x.dropna()), float(x.mean())) for session, x in side]
            say("CONTROL_SESSION", field, cell, details)
            group = [totals(x) for x in series if len(x)]
            groups.append(group)
            s, n = np.sum(group, axis=0)
            say("CONTROL", field, cell, s / n, "bins", int(n), "sessions", len(group))
        say("CONTROL_DIFF", field, bootstrap(*groups))

    for cell in COMMERCIAL:
        for direction in ("DL", "UL"):
            side = table.loc[(table.cell == cell) & (table.direction == direction)]
            quantiles = side.groupby("session").owd_ms.quantile([0.5, 0.95]).unstack()
            spread = (quantiles[0.95] - quantiles[0.5]).dropna()
            say("OWD_SPREAD", cell, direction, spread.median(), "sessions", len(spread),
                "bins", side.owd_ms.count())


def load_panel(path):
    with np.load(path, allow_pickle=False) as panel:
        return dict(panel)


def show_quartiles(panels):
    path_pattern = f"{COMMERCIAL[1]}__*__DL__epoch__1000.npz"
    data = [(p.name.split("__")[1], load_panel(p)) for p in sorted(panels.glob(path_pattern))]
    observed = np.concatenate([d["other_prb"][np.isfinite(d["other_prb"])] for _, d in data])
    cuts = np.quantile(observed, [0.25, 0.5, 0.75])
    top, bottom = [], []
    for session, d in data:
        load, delay = d["other_prb"], d["owd_ms"]
        valid = d["radio_valid"] & np.isfinite(load) & np.isfinite(delay)
        high = delay[valid & (load > cuts[2])]
        low = delay[valid & (load <= cuts[0])]
        if len(high) and len(low):
            top.append(totals(high))
            bottom.append(totals(low))
            say("QUARTILE_SESSION", session, len(high), len(low), "high - low ms", high.mean() - low.mean())
    say("QUARTILE", cuts.tolist(), "bins", int(np.sum(top, axis=0)[1]),
        int(np.sum(bottom, axis=0)[1]), "paired sessions", len(top),
        "high - low", bootstrap(top, bottom, paired=True))
    say("QUARTILE_EQUAL_SESSION_WEIGHT", bootstrap([(s / n, 1) for s, n in top],
                                                   [(s / n, 1) for s, n in bottom], paired=True))


def trailing(values, width, minimum):
    return pd.Series(np.r_[np.nan, values[:-1]]).rolling(width, min_periods=minimum).median().to_numpy()


def app_events(values, field):
    margin, _ = METRICS[field]
    increasing = margin > 0
    baseline = trailing(values, 10, 8)
    threshold = margin if increasing else np.fmax(3 if field == "fps" else 0, -margin * baseline)
    deviation = values - baseline if increasing else baseline - values
    proposals = np.flatnonzero((deviation >= threshold) & (threshold > 0))
    cursor = 0
    for index in proposals:
        if index < cursor:
            continue
        ref = baseline[index]
        required = threshold if increasing else threshold[index]
        tail = values[index:]
        exceeds = (tail - ref if increasing else ref - tail) >= required
        stop = np.flatnonzero(~exceeds)
        cursor = index + (stop[0] if len(stop) else len(tail))
        yield index, cursor, ref, values[index], cursor == len(values) or not np.isfinite(values[cursor])


def true_runs(mask):
    starts = np.flatnonzero(mask & ~np.r_[False, mask[:-1]])
    stops = 1 + np.flatnonzero(mask & ~np.r_[mask[1:], False])
    return starts, stops


def radio_intervals(data):
    load, retx, mcs = (data[key] for key in ("own_mbps", "retx", "mcs"))
    load_ref, retx_ref, mcs_ref = (trailing(a, 50, 40) for a in (load, retx, mcs))
    conditions = {
        "tbs_dip": (load_ref > 0) & (load_ref - load >= 0.5 * load_ref),
        "retx_burst": (retx >= 0.2) & (retx - retx_ref >= 0.1),
        "mcs_drop": mcs_ref - mcs >= 4,
        "grant_gap": data["own_grants"] == 0,
    }
    return {kind: true_runs(mask) for kind, mask in conditions.items()}


def screen(second, tenth, intervals, field, event, lookback=2, shift=0, service="own_mbps"):
    i, end, ref, onset, _ = event
    _, layer = METRICS[field]
    if tenth is None or layer != "packet" and not second[f"{layer}_align_valid"][i]:
        return "unaligned", None
    time = second["t_ms"][i] + shift
    clock = tenth["t_ms"]
    a, b = np.searchsorted(clock, [time - lookback * 1000, time + 1000])
    covered = tenth["radio_valid"][a:b]
    if covered.sum() < 8 * (lookback + 1):
        return "unaligned", None

    nearby = []
    active = np.zeros(b - a, dtype=bool)
    for kind, (starts, stops) in intervals.items():
        lo = np.searchsorted(stops, a, side="right")
        hi = np.searchsorted(starts, b)
        for left, right in zip(starts[lo:hi], stops[lo:hi], strict=True):
            active[max(a, left) - a:min(b, right) - a] = True
            nearby.append((kind, clock[left], right - left))
    if not nearby:
        return "no_temporal", None
    kind, stamp, slots = min(nearby, key=lambda x: (abs(time - x[1]), x[1] > time))
    detail = kind, (time - stamp) / 1000, 10 * (end - i) / slots

    if "send_mbps" not in second or field == "jb_ms":
        return "size_unassessable", detail
    x, y = np.searchsorted(second["t_ms"], [time - 10000, time])
    send = second["send_mbps"]
    sender_valid = second["sender_align_valid"]
    prior = send[x:y][sender_valid[x:y] & np.isfinite(send[x:y])]
    if len(prior) < 8 or (base := np.median(prior)) <= 0:
        return "size_unassessable", detail
    supply = tenth[service][a:b][covered & active]
    if not len(supply) or not np.isfinite(supply).all():
        return "size_unassessable", detail
    if field == "fps" and (not sender_valid[i] or not np.isfinite(send[i]) or send[i] < 0.8 * base):
        return "size_unassessable", detail
    remaining = np.maximum(0, base - supply).sum() * 0.1
    required = base * ((onset - ref) / 1000 if layer == "packet" else (ref - onset) / ref)
    return ("time_and_size" if remaining >= required else "time_only"), detail


def show_episodes(panels):
    statuses = defaultdict(Counter)
    durations = defaultdict(list)
    gcc_coverage = defaultdict(set)
    ratios = defaultdict(list)
    private_owd = defaultdict(Counter)
    variants = {
        "default": {},
        "1s": {"lookback": 1},
        "5s": {"lookback": 5},
        "-100ms": {"shift": -100},
        "+100ms": {"shift": 100},
        "rv0": {"service": "rv0_mbps"},
    }
    for path in sorted(panels.glob("*__1000.npz")):
        cell, session, direction, domain, _ = path.stem.split("__")
        second = load_panel(path)
        tenth = load_panel(path.with_name(path.name.replace("__1000.npz", "__100.npz"))) if domain == "epoch" else None
        intervals = radio_intervals(tenth) if tenth is not None else {}
        for field in METRICS.keys() & second.keys():
            values = second[field]
            if field == "gcc_mbps" and np.any(np.isfinite(values) & np.isfinite(trailing(values, 10, 8))):
                gcc_coverage[cell, direction].add(session)
            for event in app_events(values, field):
                i, end, _, _, censored = event
                status, detail = screen(second, tenth, intervals, field, event)
                statuses[cell, session, "default"][status] += 1
                if cell.startswith("Private_") and direction == "DL" and field == "owd_ms":
                    private_owd[cell, session][status] += 1
                if cell in COMMERCIAL:
                    for name, args in variants.items():
                        if name != "default":
                            state, _ = screen(second, tenth, intervals, field, event, **args)
                            statuses[cell, session, name][state] += 1
                if field == "gcc_mbps":
                    durations[cell, direction].append((session, end - i, censored))
                    if detail is not None and detail[0] == "tbs_dip":
                        ratios[cell, direction, session].append(detail[1:])

    for cell in COMMERCIAL:
        for direction in ("DL", "UL"):
            all_events = durations[cell, direction]
            long = [event for event in all_events if event[1] > 30]
            say("GCC_GT30", cell, direction, f"{len(long)}/{len(all_events)}",
                "eligible sessions", sorted(gcc_coverage[cell, direction]),
                "sessions_with_any", sorted({s for s, _, _ in all_events}),
                "sessions_with_long", sorted({s for s, _, _ in long}),
                "censored_long", sum(censored for _, _, censored in long),
                "p95", np.quantile([d for _, d, _ in all_events], .95))
        for variant in variants:
            groups = []
            overall = Counter()
            for (c, session, v), counted in sorted(statuses.items()):
                if c == cell and v == variant:
                    missing = counted["time_only"] + counted["no_temporal"]
                    scored = missing + counted["time_and_size"]
                    overall.update(counted)
                    if scored:
                        groups.append((missing, scored))
            say("RAN_SCREEN", cell, variant, dict(overall), "total", overall.total(),
                "unexplained/scored", np.sum(groups, axis=0).tolist(),
                "sessions", len(groups), "share, CI", bootstrap(groups))
        g = [np.asarray(a) for (c, direction, _), a in sorted(ratios.items())
             if c == cell and direction == "DL"]
        if len(g) > 1:
            say("DURATION_RATIO", cell, "DL", sum(map(len, g)), "sessions", len(g),
                "lag, CI", median_ci([a[:, 0] for a in g]),
                "ratio, CI", median_ci([a[:, 1] for a in g]))
        else:
            say("DURATION_RATIO", cell, "DL", sum(map(len, g)), "sessions", len(g),
                "lag; ratio", np.median(np.concatenate(g), axis=0).tolist())
    for cell in ("Private_Amarisoft", "Private_Mosolabs"):
        combined = Counter()
        for (c, _, variant), group in statuses.items():
            if c == cell and variant == "default":
                combined.update(group)
        say("PRIVATE_RAN_SCREEN", cell, dict(combined))
    for cell, session in (("Private_Amarisoft", "0421"), ("Private_Amarisoft", "0501"),
                          ("Private_Mosolabs", "0426")):
        say("PRIVATE_DL_OWD_EPISODES", cell, session, private_owd[cell, session].total())


def replay_acf():
    archive_path = DATA / "CellReplay/cellular-traces.zip"
    with zipfile.ZipFile(archive_path) as archive:
        with archive.open("verizon/crowded/up-heavy-pdo") as stream:
            ticks = np.fromiter(map(int, stream), dtype=np.int64)
    assert ticks[0] == 0 and np.all(ticks[1:] >= ticks[:-1])
    say("PDO", len(ticks), "first/last ms", int(ticks[0]), int(ticks[-1]),
        "non-distinct ticks", int(len(ticks) - np.unique(ticks).size))
    for width in (10, 100, 1000):
        # Keep complete bins from time zero. Repeat timestamps count separately.
        n = int(ticks[-1] // width)
        counts = np.bincount(ticks // width)[:n]
        centered = counts - counts.mean()
        fft = np.fft.rfft(centered, 2 * n)
        lags = np.arange(60000 // width + 1)
        autocov = np.fft.irfft(np.abs(fft)**2, 2 * n)[lags] / (n - lags)
        acf = autocov / autocov[0]
        crossing = np.flatnonzero(acf <= np.exp(-1))[0]
        direct = [np.mean(centered[:n - lag] * centered[lag:]) / np.mean(centered**2)
                  for lag in (crossing - 1, crossing)]
        assert direct[0] > np.exp(-1) >= direct[1]
        say("ACF", width, "ms", crossing * width / 1000, "s", "n", n, "neighbor ACF", direct)


def only(directory, pattern):
    matches = sorted(directory.glob(pattern))
    if len(matches) > 1:
        raise ValueError((directory, pattern, matches))
    return matches[0] if matches else None


def video_ids(directory, pattern):
    path = only(directory, pattern)
    if path is None:
        return set()
    data = pd.read_csv(path, usecols=["kind", "ssrc"], index_col=False)
    return set(data.loc[data.kind.eq("video"), "ssrc"].dropna().astype(int))


def published_packets(path, ids):
    keys = ["rtp_ssrc", "rtp_seq", "rtp_ts", "frame_len", "owd_ms",
            "ts_s_ue", "ts_us_ue", "ts_s_core", "ts_us_core"]
    p = pd.read_csv(path, usecols=keys, index_col=False).dropna(subset=[k for k in keys if k != "frame_len"])
    p = p.loc[p.rtp_ssrc.isin(ids)].copy()
    for end in ("ue", "core"):
        p[end] = 1000.0 * p[f"ts_s_{end}"] + p[f"ts_us_{end}"] / 1000.0
    return p


def negative_owd():
    checks = [("Private_Mosolabs", "0426"), ("Private_Amarisoft", "0421"),
              ("Private_Amarisoft", "0501")]
    for cell, session in checks:
        source = PDC / cell / f"data_exp{session}"
        ids = video_ids(source, "*-out-rtp-1.csv") | video_ids(source, "*-in-rtp-2.csv")
        path = only(source, "*-join-pkts-down.csv")
        if path:
            p = published_packets(path, ids)
            # Compare timestamps as integers in microseconds.
            diff = (p.ts_s_ue - p.ts_s_core) * 1_000_000 + p.ts_us_ue - p.ts_us_core
            say("NEGATIVE_OWD", cell, session, f"{(diff < 0).sum()}/{len(p)}",
                "published column", int((p.owd_ms < 0).sum()))
        else:
            dtype = [("ssrc", "<u4"), ("seq", "<u2"), ("rtpts", "<u4"), ("ms", "<f8"), ("length", "<u4")]
            keys = ["ssrc", "seq", "rtpts"]
            sides = []
            for name in ("ue", "core"):
                capture = D2 / "inputs" / cell / f"data_exp{session}" / f"{name}.rtp.gz"
                with gzip.open(capture, "rb") as handle:
                    p = pd.DataFrame(np.frombuffer(handle.read(), dtype=dtype))
                sides.append(p.loc[p.ssrc.isin(ids), keys + ["ms"]].drop_duplicates(keys, keep=False)
                             .set_index(keys).rename(columns={"ms": name}))
            joined = sides[0].join(sides[1], how="inner", validate="one_to_one")
            say("NEGATIVE_OWD", cell, session, f"{(joined.ue < joined.core).sum()}/{len(joined)}")


def rnti_gap():
    source = PDC / "Private_Amarisoft/data_exp0421"
    for f in ("rnti.txt", "notes.txt"):
        say("RNTI_INPUT", f, " / ".join(x for x in (source / f).read_text().splitlines()
                                       if f == "rnti.txt" or "rnti" in x.lower()))
    recovered = D2 / "inputs/Private_Amarisoft/data_exp0421"
    for direction in ("UL", "DL"):
        phy = pd.read_csv(recovered / f"gnb_{direction.lower()}_webrtc_parsed.csv",
                          usecols=["RNTI"], dtype=str)
        ids = phy.RNTI.str.lower().value_counts()
        say("RNTI_PHY_RECORDS", direction, {rnti: int(ids.get(f"{rnti:04x}", 0)) for rnti in (24147, 24167)})
    for version in ("before", "after"):
        for path in sorted((D2 / f"raw/rnti0421_{version}").glob("*__100.npz")):
            with np.load(path, allow_pickle=False) as panel:
                a, b = true_runs(panel["own_grants"] == 0)
            direction = path.stem.split("__")[2]
            say("RNTI_GAP", version, direction, "episodes", len(a),
                "max s", np.max(b - a, initial=0) / 10)


def clock_fit(out, times, sizes):
    if len(times) < 100 or not (out.packets_sent > 0).any():
        return np.nan, np.nan
    t = out.timestamp.to_numpy(dtype=float)
    edges = np.arange(t[0], t[-1], 100)
    traffic = np.diff(np.interp(edges, t, out.bytes_sent))
    anchor = times[0] - out.loc[out.packets_sent > 0, "timestamp"].iloc[0]
    prefix = np.r_[0, np.cumsum(sizes)]
    winner, best = np.nan, -np.inf
    for shift in range(-5000, 5001, 10):
        offset = anchor + shift
        indices = np.searchsorted(times, edges + offset, side="right")
        counts = np.diff(prefix[indices])
        if np.std(counts) > 0 and np.std(traffic) > 0:
            score = np.corrcoef(traffic, counts)[0, 1]
            if score > best:
                winner, best = offset, score
    return winner, best


def g0_proposals(gcc_path):
    with gcc_path.open(newline="") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        names = {k: header.index(k) for k in
                 ("component", "timestamp_ms", "pushback_target_rate_bps", "bandwidth_state")}
        rates, overs = [], []
        previous_overuse = False
        for row in reader:
            component = row[names["component"]]
            stamp = float(row[names["timestamp_ms"]])
            if component == "network_controller":
                rate = row[names["pushback_target_rate_bps"]]
                if rate:
                    rates.append((stamp, float(rate)))
            elif component == "trendline":
                overuse = row[names["bandwidth_state"]] == "overusing"
                if overuse and not previous_overuse:
                    overs.append(stamp)
                previous_overuse = overuse

    rates.sort(key=lambda pair: pair[0])
    t, rate = np.array(rates).T
    warm = t[0] + 30000
    high = pd.Series(rate, index=pd.to_datetime(t, unit="ms")).rolling("1s", closed="left").max()
    drops = t[rate <= 0.8 * high.to_numpy()]
    candidates = sorted(c for c in (*drops, *overs) if c >= warm)
    prior, hold_to = -np.inf, -np.inf
    for stamp in candidates:
        if stamp < hold_to or stamp - prior < 1000:
            continue
        left, onset = np.searchsorted(t, [stamp - 5000, stamp])
        if left == onset:
            continue
        recovery = 0.9 * rate[left:onset].mean()
        last = np.searchsorted(t, stamp + 2000, side="right")
        dips = np.flatnonzero(rate[onset:last] < recovery)
        hold_to = stamp
        if len(dips):
            first_after = onset + dips[0] + 1
            hit = np.flatnonzero(rate[first_after:] >= recovery)
            hold_to = t[first_after + hit[0]] if len(hit) else np.inf
        prior = stamp
        yield stamp


def replay_g0():
    for cell in COMMERCIAL:
        summary = defaultdict(lambda: [0, 0])
        for directory in sorted((PDC / cell).glob("data_exp*")):
            session = directory.name.removeprefix("data_exp")
            for direction, peer, link, tap in (("DL", 1, "down", "core"), ("UL", 2, "up", "ue")):
                pkt = only(directory, f"*-join-pkts-{link}.csv")
                gcc = only(directory, f"*-gcc-{peer}.csv")
                out_path = only(directory, f"*-out-rtp-{peer}.csv")
                if not all((pkt, gcc, out_path)):
                    continue
                out = pd.read_csv(out_path, usecols=["kind", "timestamp", "bytes_sent", "packets_sent", "ssrc"],
                                  index_col=False)
                out = out.loc[out.kind.eq("video") & out.timestamp.notna()].sort_values("timestamp", kind="stable")
                out = out.drop_duplicates("timestamp", keep="last")
                p = published_packets(pkt, set(out.ssrc.dropna())).sort_values(tap)
                times = p[tap].to_numpy()
                offset, corr = clock_fit(out, times, p.frame_len.to_numpy())
                if not corr >= 0.5:
                    say("G0_ALIGNMENT_EXCLUDED", cell, session, direction, corr)
                    continue
                onboard = times - offset
                grid = np.arange(onboard[0], onboard[-1], 50)
                events = list(g0_proposals(gcc))
                # Even a right-censored T_net counts as evaluable: a >=20 packet
                # baseline and >20 grid samples from onset are sufficient.
                evaluable = sum(
                    bool(np.searchsorted(onboard, start) - np.searchsorted(onboard, start - 10000) >= 20
                         and len(grid) - np.searchsorted(grid, start) > 20)
                    for start in events
                )
                summary[session][0] += len(events)
                summary[session][1] += evaluable
                say("G0_DIRECTION", cell, session, direction, len(events), evaluable, "r", corr)
        say("G0", cell, dict(summary), "candidates", sum(x[0] for x in summary.values()),
            "OWD evaluable", sum(x[1] for x in summary.values()), "contributing sessions",
            sum(x[1] > 0 for x in summary.values()), "sessions checked", len(summary))


def provenance(panels):
    local = ZoneInfo("Asia/Ho_Chi_Minh")
    root = Path(__file__).resolve().parent.parent
    paths = [root / "D2" / f for f in ("CHOICES.md", "REPORT.md", "PHENOMENA.csv")]
    paths += [D2 / "raw" / f for f in ("choices.lock.sha256", "pilot_ingest.log", "pilot_analyze.log",
                                        "main_published.log", "analyze.log", "final_analyze.log",
                                        "summary/episodes_app.csv")]
    for path in paths:
        say("MTIME", datetime.fromtimestamp(path.stat().st_mtime, local).isoformat(), path)
    for p in sorted(panels.glob("T-Mobile_*.json")):
        record = json.loads(p.read_text())["inventory"][0]
        if record["video"] == "15min":
            stamp = datetime.fromtimestamp(record["file_epoch_ms"] / 1000, ZoneInfo("America/New_York"))
            say("CONTROL_LOCAL_DATE", p.stem, stamp.isoformat(), record["packet_source"])


if __name__ == "__main__":
    panels = D2 / "raw/panels"
    say("R2 independent replay; seed", SEED, "bootstrap draws", 1000, "NumPy", np.__version__,
        "pandas", pd.__version__)
    provenance(panels)
    show_comparison()
    show_quartiles(panels)
    show_episodes(panels)
    replay_acf()
    negative_owd()
    rnti_gap()
    replay_g0()

"""Independent R1 recount for Doan Van Tai (Codex, 11/12/2026, R1_review_D1_G1)."""

from hashlib import sha256
from pathlib import Path
import random
import re
import sqlite3
from statistics import median
import subprocess

import numpy as np
import pandas as pd


REPORTS = Path(__file__).resolve().parents[1]
PAPERS = Path.home() / "papers/r2"
D1 = PAPERS / "p3disc/D1"
DATA = PAPERS / "rediscovery/datasets"
SMEC = PAPERS / "ranmec/smec_full/measurements"
WHEELS = DATA / "Wheels_IMC23"
SEED = 20261211
MICROSECOND = 1_000_000


def verify_manifest(file, workdir):
    cmd = ["sha256sum", "-c", str(file)]
    proc = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True, check=False)
    lines = proc.stdout.splitlines()
    count = len(file.read_text().splitlines())
    ok = sum(line.endswith(": OK") for line in lines)
    print(" ".join(cmd), f"(cwd={workdir}): {ok}/{count} OK, {count - ok} failures, exit={proc.returncode}")
    for line in lines:
        if not line.endswith(": OK"):
            print(line)
    if proc.stderr:
        print(proc.stderr.rstrip())


def e2e_records(folder):
    for path in sorted(folder.glob("latency_*.txt*")):
        content = path.read_bytes()
        rows = []
        frames = {}
        header, *body = content.decode().splitlines()
        assert header.lstrip().startswith("Frame"), path
        for line in body:
            if not line.strip():
                continue
            frame, latency = re.fullmatch(r"\s*(\d+)\s+(\d+(?:\.\d+)?)\s*ms\s*", line).groups()
            frame, latency = int(frame), float(latency)
            rows.append(latency)
            frames[frame] = min(frames.get(frame, latency), latency)
        yield sha256(content).hexdigest(), rows, frames


def max_run(indices):
    return max((len(run) for run in consecutive_runs(indices)), default=0)


def consecutive_runs(indices):
    run = []
    for i in sorted(indices):
        if run and i != run[-1] + 1:
            yield run
            run = []
        run.append(i)
    if run:
        yield run


def session_counts(folder, budget=100):
    return {
        digest: (sum(latency > budget for latency in frames.values()), len(frames))
        for digest, _, frames in e2e_records(folder)
    }


def smec_recount():
    _, raw, frames = next(e2e_records(SMEC / "e2e-results/ar/Dallas/result-busy"))
    for budget in [100, 200]:
        bad = [k for k, latency in frames.items() if latency > budget]
        longest = max(consecutive_runs(bad), key=len)
        left, right = longest[0], longest[-1]
        print(f"Dallas AR busy >{budget} ms: {len(bad)}/{len(frames)}, "
              f"longest={len(longest)} (ID {left}..{right}; adjacent IDs observed={left-1 in frames}/{right+1 in frames}); "
              f"all {len(raw)} rows before dedup")
    site_rates = {}
    for city in ["Seoul", "Nanjing"]:
        folder = SMEC / "e2e-results" / "ss" / city / "result-nostress"
        sessions = list(e2e_records(folder))
        raw_rows = [v for _, raw, _ in sessions for v in raw]
        inclusive_misses = sum(v >= 100 for v in raw_rows)
        print(f"{city} SS raw >=100 ms: {inclusive_misses}/{len(raw_rows)} "
              f"= {100 * inclusive_misses / len(raw_rows):.6f}%; "
              f"equal-100={raw_rows.count(100)}; files={len(sessions)}")
        for budget in [100, 200]:
            counts = np.array(list(session_counts(folder, budget).values()))
            n_bad, n_all = counts.sum(axis=0)
            site_rates[city, budget] = 100 * n_bad / n_all
            print(f"{city} SS unique >{budget} ms: {n_bad}/{n_all}, {100*n_bad/n_all:.6f}%")
    for budget in [100, 200]:
        print(f"Nanjing-Seoul SS >{budget} ms: "
              f"{site_rates['Nanjing', budget] - site_rates['Seoul', budget]:+.6f} pp")

    base = SMEC / "e2e-results-compute-contention/ar/Nanjing"
    conditions = ["nostress", "sm-20"]
    counts = {c: session_counts(base / f"result-{c}") for c in conditions}
    # The wide map bootstraps the whole app/city/study stratum, including other stress
    # levels. A draw omitting either of the two compared levels cannot yield a gap.
    sessions = sorted({key for folder in base.glob("result-*") if folder.is_dir()
                       for key in session_counts(folder)})
    weights = np.random.default_rng(SEED).multinomial(
        len(sessions), np.repeat(1 / len(sessions), len(sessions)), size=299)
    replicates, rates = [], []
    for c in conditions:
        per_session = np.array([counts[c].get(key, (0, 0)) for key in sessions])
        bad, total = per_session.sum(axis=0)
        print(f"Nanjing AR {c}: {bad}/{total}; {len(counts[c])} sessions")
        rates.append(100 * bad / total)
        boot_bad, boot_total = (weights @ per_session).T
        replicates.append(np.divide(100 * boot_bad, boot_total,
                                    out=np.full(299, np.nan), where=boot_total > 0))
    delta = replicates[1] - replicates[0]
    valid = delta[np.isfinite(delta)]
    assert valid.size >= 0.9 * len(delta)
    lo, hi = np.percentile(valid, [2.5, 97.5])
    print(f"Nanjing AR sm-20 vs no stress: {rates[1]-rates[0]:+.6f} pp, "
          f"CI95 [{lo:+.6f}, {hi:+.6f}] pp; {valid.size}/299 nonempty draws, "
          f"{len(sessions)} sessions in resampling stratum, seed={SEED}")


def epoch_us(series):
    return pd.to_datetime(series, utc=True, format="mixed").astype("datetime64[us, UTC]").astype("int64")


def recovery(samples, start, end, cutoff):
    """Event status and duration eligibility, using integer microseconds throughout."""
    baseline = [bad for t, bad in samples if start - MICROSECOND - 10 <= t < start]
    pre_bad = baseline[-1] if baseline else None
    after = [(t, bad) for t, bad in samples if start <= t < min(end + 5 * MICROSECOND, cutoff)]
    near = [(t, bad) for t, bad in after if t <= end + MICROSECOND + 10 and bad is not None]
    if not near:
        return "no_app_near_event", None, pre_bad
    onset = next((t for t, bad in near if bad), None)
    if onset is None:
        return "no_harm", None, pre_bad
    last = onset
    first_good = None
    for t, bad in after:
        if t <= onset:
            continue
        if bad is None or t - last > MICROSECOND + 10:
            return "harm_gap_censored", None, pre_bad
        if bad:
            first_good = None
        elif first_good is None:
            first_good = t
        else:
            return "observed_recovery", (first_good - onset, pre_bad is False), pre_bad
        last = t
    return "harm_right_censored", None, pre_bad


def wheels_recount():
    offsets = [-100_000, 0, 100_000]
    total = 0
    found = {shift: [] for shift in offsets}
    near_counts, outside_counts = [], []
    for path in sorted(WHEELS.glob("app-*.csv")):
        run = path.stem.split("-")[1]
        radio = pd.read_csv(WHEELS / f"xcal-{run}.csv", usecols=["TIME_STAMP", "Event 5G-NR/LTE Events"])
        radio = radio.dropna().assign(us=lambda t: epoch_us(t.TIME_STAMP)).sort_values("us", kind="stable")
        event_rows = [(t, label.strip()) for (_, label, t) in radio.itertuples(index=False, name=None)
                      if label.strip() in {"Handover Attempt", "Handover Success"}]
        attempts = [(t, event_rows[i+1][0] if i+1 < len(event_rows)
                    and event_rows[i+1][1] == "Handover Success"
                    and event_rows[i+1][0] - t <= 2 * MICROSECOND else None)
                    for i, (t, label) in enumerate(event_rows) if label == "Handover Attempt"]
        app = pd.read_csv(path).sort_values("avail", kind="stable")
        capture_us = app.avail * 1000
        near_ho = pd.Series(False, index=app.index)
        for start, end in attempts:
            if end is not None:
                near_ho |= capture_us.between(start - MICROSECOND, end + MICROSECOND)
        miss_100 = (app.recv - app.avail).gt(100)
        near_counts.append((int((miss_100 & near_ho).sum()), int(near_ho.sum())))
        outside_counts.append((int((miss_100 & ~near_ho).sum()), int((~near_ho).sum())))
        samples = []
        for row in app.itertuples():
            valid = row.avail <= row.enc_fin <= row.offload <= row.recv and 0 <= row.inf <= row.recv-row.offload
            samples.append((row.avail * 1000, row.recv-row.avail > 200 if valid else None))
        total += sum(end is not None for _, end in attempts)
        for i, (start, end) in enumerate(attempts):
            if end is None:
                continue
            cutoff = attempts[i+1][0] if i+1 < len(attempts) else float("inf")
            for shift in offsets:
                status, harm, pre_bad = recovery(samples, start+shift, end+shift, cutoff+shift)
                if harm is not None and harm[1]:
                    found[shift].append(harm[0] / (end-start))
                print(f"Wheels AR {run} shift={shift/1000:+.0f} ms duration={(end-start)/1000:.3f} ms "
                      f"status={status} pre_bad={pre_bad} recovered_harm_ms={harm[0]/1000 if harm else None}")
    for shift, ratios in found.items():
        print(f"Wheels AR shift={shift/1000:+.0f} ms: {len(ratios)}/{total} eligible, ratios={ratios}")
    for label, counts in [("near HO", near_counts), ("outside HO", outside_counts)]:
        misses, frames = np.sum(counts, axis=0)
        print(f"Wheels AR {label}, >100 ms: {misses}/{frames} offloads, "
              f"{sum(frames > 0 for _, frames in counts)} sessions")

    paths = {p.stem.rsplit("_", 1)[-1]: p for p in WHEELS.glob("2022_*.csv")}
    seconds = pd.concat([pd.read_csv(p).set_index("TIME_STAMP")[[field]]
                         for p, field in [(paths["bitrate"], "bitrate"), (paths["framedrop"], "Number of frames dropped"),
                                          (paths["timing"], "network")]], axis=1).sort_index()
    prior = seconds.bitrate.shift()
    eligible = (pd.to_datetime(seconds.index).to_series(index=seconds.index).diff().dt.total_seconds().eq(1)
                & prior.gt(0) & seconds.bitrate.ge(0))
    cuts = eligible & seconds.bitrate.le(0.7 * prior)
    dropped = seconds["Number of frames dropped"]
    drop_seconds = epoch_us(pd.Series(dropped.index[dropped.gt(0)])) // MICROSECOND
    print(f"Steam bitrate cuts: {cuts.sum()}/{eligible.sum()}; "
          f"drop seconds: {dropped.gt(0).sum()}/{dropped.count()}; longest={max_run(drop_seconds)} s")


def remote_recount():
    root = DATA / "IMC22_Remote_Piloting"
    ho = pd.read_csv(root / "handovers-fig4a+10b.csv", usecols=["start_ts", "end_ts", "flight_ts",
                                                                "flight", "pi", "provider", "duration"])
    ho["start"] = epoch_us(ho.start_ts)
    ho["end"] = epoch_us(ho.end_ts)
    # Source precision is microseconds. The recorded duration must agree with both edges.
    valid = ho.end.ge(ho.start) & (((ho.end-ho.start)/MICROSECOND - ho.duration).abs().le(0.000003))
    print(f"Remote RRC: {valid.sum()} valid, {ho.loc[valid, ['flight_ts', 'pi']].drop_duplicates().shape[0]} flight_ts x pi clusters, "
          f"median {ho.loc[valid].duration.median()*1000:.6f} ms; max {ho.loc[valid].duration.max():.6f} s")
    with sqlite3.connect((root / "test.sqlite3").as_uri() + "?mode=ro", uri=True) as db:
        recordings = pd.read_sql_query(
            'SELECT s.index_id, s.ts, s.rtt, s.hi_seq_acked, i.day, i.pi, i.provider '
            'FROM scream s JOIN "index" i ON i.id = s.index_id ORDER BY s.index_id, s.ts', db)
    for recording, app in recordings.groupby("index_id"):
        meta = app.iloc[0]
        day = pd.to_datetime(meta.day[:6], format="%y%m%d", utc=True)
        ts = epoch_us(app.ts)
        same = ho.pi.eq(meta.pi) & ho.provider.eq(meta.provider) & ho.start_ts.str.startswith(day.date().isoformat())
        matched = ho.loc[same & ho.start.ge(ts.min()) & ho.end.le(ts.max()) & valid].sort_values("start")
        unique_flight = matched.flight.notna().all() and matched.flight.nunique() == 1
        print(f"Remote SCReAM #{recording}: {len(matched) if unique_flight else 0}/{same.sum()} same-date/Pi/provider HO, "
              f"unique flight={unique_flight}, RRC median {matched.duration.median()*1000:.6f} ms; "
              f"{len(ts)} transport samples, median step {ts.diff().median()/1000:.6f} ms, "
              f"median non-startup RTT cadence {ts[app.rtt.gt(0) | app.hi_seq_acked.gt(0)].diff().median()/1000:.6f} ms")
        if not unique_flight:
            continue
        samples = [(t, rtt > 100 if pd.notna(rtt) and rtt >= 0 and (rtt != 0 or ack != 0) else None)
                   for t, rtt, ack in zip(ts, app.rtt, app.hi_seq_acked)]
        ratios = []
        for event, cutoff in zip(matched.itertuples(), [*matched.start.iloc[1:], float("inf")]):
            _, harm, _ = recovery(samples, event.start, event.end, cutoff)
            if harm is not None and harm[1] and event.duration > 0:
                ratios.append(harm[0] / MICROSECOND / event.duration)
        print(f"Remote SCReAM eligible RTT ratios: {len(ratios)}/{len(matched)}, median {median(ratios):.6f}x")


def webrtc_recount():
    session, vmaf, rsrp, speed = "Folder Name", "Average VMAF", "PCC Serving Cell RSRP(dBm)", "GPS Speed"
    ul_rate = "APP Throughput UL(kbit/s)"
    df = pd.read_csv(DATA / "RealTime_Uplink_4G5G/webrtc_aggregated.csv",
                     usecols=[session, vmaf, rsrp, speed, ul_rate])
    df = df.loc[df[vmaf].ge(0)]
    weak = df[rsrp].gt(-110) & df[rsrp].le(-100)
    strong = df[rsrp].gt(-90) & df[rsrp].le(-80)
    subsets = [("all speeds", df[vmaf].notna()), ("speed=0", df[speed].eq(0)),
               ("speed>0", df[speed].gt(0)), ("UL app throughput>0", df[ul_rate].gt(0))]
    for label, mask in subsets:
        left, right = df.loc[weak & mask], df.loc[strong & mask]
        print(f"Vilnius {label}: strong {right[vmaf].mean():.6f} ({len(right)} bins/{right[session].nunique()} sessions), "
              f"weak {left[vmaf].mean():.6f} ({len(left)} bins/{left[session].nunique()} sessions), "
              f"union {(df.loc[mask & (weak | strong), session]).nunique()}/{df[session].nunique()} sessions, "
              f"gap {right[vmaf].mean()-left[vmaf].mean():+.6f} VMAF points")


def g1_sample():
    content = (PAPERS / "p3disc/G1_ws/out/KNOWN.md").read_text()
    section = content.split("\n## 1. ", 1)[1].split("\n## 2. ", 1)[0]
    rows = [(i, re.match(r"\| ([A-Z]+-\d+) \|", line)[1])
            for i, line in enumerate(section.splitlines(), content.split("\n## 1. ", 1)[0].count("\n") + 2)
            if re.match(r"\| [A-Z]+-\d+ \|", line)]
    random.seed(SEED)
    print(f"G1 section 1 has {len(rows)} rows, seed={SEED}, sample in draw order (line, ID): {random.sample(rows, 10)}")


if __name__ == "__main__":
    verify_manifest(D1 / "SHA256SUMS", D1)
    verify_manifest(D1 / "INPUTS.sha256", D1)
    for name in ["CHOICES", "CHOICES_REMOTE_JOIN"]:
        verify_manifest(D1 / f"{name}.before.sha256", REPORTS)
    smec_recount()
    wheels_recount()
    remote_recount()
    webrtc_recount()
    g1_sample()

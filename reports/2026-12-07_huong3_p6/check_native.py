"""Independently count native radiobearer events from immutable CSVs."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import csv
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
msec = 1_000_000
deadlines = (8, 12, 20)


def main():
    manifest = json.loads((ROOT / "manifest.json").read_text())
    reported = json.loads((ROOT / "summary.json").read_text())
    totals = {d: Counter() for d in deadlines}
    pairs, grants, q0 = {}, {}, Counter()
    checked = Counter()
    for item in manifest:
        seq, mode = item["id"], item["mode"]
        raw = (ROOT / item["csv"]).read_bytes()
        assert sha256(raw).hexdigest() == item["sha256"]
        parsed = list(csv.DictReader(io.StringIO(raw.decode())))
        assert len(parsed) == item["rows"]
        if mode in {"bypass", "regular"}:
            pairs[seq, mode] = [(r["kind"], r["t_ns"], r["seq"], r["bytes"]) for r in parsed
                                if r["kind"] in {"tx", "rx", "mac"}]
        grant = Counter()
        for r in parsed:
            t = int(r["t_ns"]) // msec
            if r["kind"] == "mac" and 320 <= t < 388:
                grant[t] += int(r["bytes"])
        grants[seq, mode] = grant
        if mode != "regular":
            continue
        received, arrivals, attempted = {}, {}, {}
        for r in parsed:
            p = int(r["seq"])
            t_ns = int(r["t_ns"])
            if r["kind"] == "ing":
                arrivals[p] = t_ns
            if r["kind"] == "reassemble":
                received[p] = t_ns
            elif r["kind"] == "piece":
                attempted.setdefault(p, []).append(t_ns)
        assert arrivals.keys() == received.keys() == attempted.keys()
        data = {p: t for p, t in arrivals.items() if 320*msec <= t < 368*msec}
        checked["eligible"] += len(data)
        checked["segmented_across_slots"] += sum(len(set(t // msec for t in attempted[p])) > 1 for p in data)
        checked["reassembled_after_tx_ms"] += sum(received[p] // msec > max(attempted[p]) // msec for p in data)
        inflight = sum(max(attempted[p]) < 320*msec <= t for p, t in received.items())
        q0["inflight"] += inflight
        q0["episodes_positive"] += inflight > 0
        for d in deadlines:
            bad = sum(received[p] - t > d*msec for p,t in data.items())
            totals[d]["misses"] += bad
            totals[d]["compliant"] += Fraction(bad, len(data)) <= Fraction(1, 20)
    controls = [i for i, mode in pairs if mode == "bypass"]
    assert all(pairs[i, "bypass"] == pairs[i, "regular"] for i in controls)
    same = sum(grants[i, "regular"] == grants[i, "probe"] for i, mode in grants if mode == "regular")
    assert checked["eligible"] == reported["modes"]["regular"]["cohort_count"]
    assert checked["segmented_across_slots"] == reported["modes"]["regular"]["scope_split_over_slots"]
    assert checked["reassembled_after_tx_ms"] == reported["modes"]["regular"]["scope_egress_not_same_ms"]
    assert q0["inflight"] == reported["modes"]["regular"]["q0_mac_inflight"]
    assert len(controls) == reported["diagnostics"]["tap_controls"]
    assert 48-same == reported["diagnostics"]["radio_pairs_grant_profile_differs"]
    for d in deadlines:
        assert totals[d]["misses"] == reported["deadline_results_ms"][str(d)]["misses_exact_ran"]
        assert totals[d]["compliant"] == reported["deadline_results_ms"][str(d)]["compliant"]
    print(json.dumps(dict(trace_hashes=len(manifest), controls=len(controls), raw_regular_checks=checked,
                          q0=q0, deadline=totals, paired_different_grant_cases=48-same), indent=2))


if __name__ == "__main__":
    main()

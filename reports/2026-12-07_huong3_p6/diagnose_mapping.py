"""Post-audit sensitivity of per-slot grant substitutions to measured delivery lag."""
from collections import Counter
import json

from audit import CONFIG, DEADLINES, END, NS, ROOT, SERVICE_END, START, UNIT, packet_misses, trace

# The native audit on this already exposed panel measured a median completion lag of about 3 ms.
# This is a look-back sensitivity, not a pre-registered separate validation.
SHIFT = 3


def by_slot(events, name):
    counts = Counter()
    for kind, t, seq, site, rnti, size in events:
        if kind == name:
            counts[t // NS] += size
    return counts


def metrics(episodes):
    result = {name: {"regular_cases": 0, "different_probe_grants": 0, "strictly_backlogged_ticks": 0,
                     "grant_bytes": 0, "submitted_bytes": 0, "rx_bytes": 0,
                     "mac_slots": 0, "claimed_larger_than_reassembly": Counter(),
                     "false_approvals": {d: Counter() for d in DEADLINES}}
              for name in CONFIG["schedulers"]}
    manifest = json.loads((ROOT / "manifest.json").read_text())
    reg = [m for m in manifest if m["mode"] == "regular"]
    for row in reg:
        e = episodes[row["id"], "regular"]
        p = episodes[row["id"], "probe"]
        rec = result[row["scheduler"]]
        rec["regular_cases"] += 1
        rec["different_probe_grants"] += e["granted_bytes"] != p["granted_bytes"]
        rec["strictly_backlogged_ticks"] += e["backlogged_start_slots"]
        rec["grant_bytes"] += sum(e["granted_bytes"])
        rec["submitted_bytes"] += sum(e["payload_bytes_submitted"])
        rec["rx_bytes"] += sum(e["completed_bytes"])

        stops = trace(row)
        grant, oh = by_slot(stops, "mac"), by_slot(stops, "overhead")
        arrival = [sum(kind == "ing" and t // NS == s for kind, t, *rest in stops)
                   for s in range(START, END)]
        # Reassembly starts from all uncompleted packets, including RLC work and in-flight PDUs.
        substitutes = {
            "TBS_current": [grant[s] // UNIT for s in range(START, SERVICE_END)],
            "TBS_delayed_3ms": [grant[s-SHIFT] // UNIT for s in range(START, SERVICE_END)],
            "TBS_minus_observed_RLC_header_delayed_3ms":
                [max(0, grant[s-SHIFT]-oh[s-SHIFT]) // UNIT for s in range(START, SERVICE_END)],
        }
        link = list(zip(e["q_bytes_start"], e["completed_bytes"], strict=True))
        rec["mac_slots"] += sum(b > 0 for b in e["granted_bytes"])
        for method, profile in substitutes.items():
            # Queue has at least one complete-packet-equivalent of eNB bytes at the slot start.
            for (q, delivered), pretend in zip(link, profile, strict=True):
                if q >= UNIT:
                    rec["claimed_larger_than_reassembly"][method] += pretend * UNIT > delivered
            q0 = e["q0_pending_tx"] if method == "TBS_current" else e["q0_pending_reassembly"]
            for d, label in zip(DEADLINES, e["traces"], strict=True):
                original = label["actual"] * 20 <= e["cohort_count"]
                predicted = packet_misses(arrival, profile, q0, len(arrival), d) * 20 <= e["cohort_count"]
                rec["false_approvals"][d][method] += predicted and not original
                rec["false_approvals"][d]["noncompliant"] += (not original and method == "TBS_current")
    return result


if __name__ == "__main__":
    with (ROOT / "episodes.jsonl").open() as file:
        episodes = {(r["id"], r["mode"]): r for r in map(json.loads, file)}
    result = metrics(episodes)
    with (ROOT / "mapping_diagnostic.json").open("x") as output:
        json.dump(result, output, indent=2)
        output.write("\n")
    print(json.dumps(result, indent=2))

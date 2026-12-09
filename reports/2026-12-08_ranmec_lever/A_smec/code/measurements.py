"""Read and join published commercial measurements. Latencies are in ms."""
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from functools import lru_cache
from hashlib import sha1, sha256
import json
from pathlib import Path
import re

import numpy as np

OUT = Path(__file__).resolve().parents[1]
SETTINGS = json.loads((OUT / "code/settings.json").read_text())
DATA = Path(SETTINGS["data"])
SLO = SETTINGS["slo_ms"]
FPS = SETTINGS["fps"]
FAMILIES = ("e2e-results", "e2e-results-compute-contention")
HEADER = {
    "Frame E2E latency(ms)": ("e2e", "frame_id e2e_ms"),
    "Frame Processing Time (ms)": ("process", "frame_id processing_ms"),
    "Frame Decode Time (ms) Encode Time (ms) Transcode Time (ms)":
        ("process", "frame_id decode_ms encode_ms transcode_interval_ms"),
    "Frame Decode Time (ms) Transcode Time (ms) Encode Time (ms) Total Time (ms)":
        ("pipeline", "frame_id decode_ms transcode_stage_ms encode_ms total_ms"),
    "Frame Inference_Time_ms Objects_Detected":
        ("inference", "server_internal_frame_index inference_ms object_count"),
    "index ul_delay_ms duration_ms packet_size sync_rtt_ms":
        ("ul", "index ul_delay_ms duration_ms packet_size_bytes sync_rtt_ms"),
    "index dl_delay_ms time_diff_ms duration_ms total_ms packet_size sync_rtt_ms":
        ("dl", "index dl_delay_ms time_diff_ms duration_ms total_ms packet_size_bytes sync_rtt_ms"),
}
FILE_TIME = re.compile(r"_(\d{8})_(\d{6})(\d{3})?(?:_|\.)")


def write_csv(name, rows):
    rows = list(rows)
    assert rows, name
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with (OUT / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        writer.writerows(rows)


def pct(numerator, denominator):
    return 100 * numerator / denominator if denominator else None


def verify_tree(manifest, commit, root):
    tree = json.loads((OUT / manifest).read_text())
    assert tree["sha"] == SETTINGS[commit] and not tree["truncated"]
    blobs = [item for item in tree["tree"] if item["type"] == "blob"]
    for item in blobs:
        data = (root / item["path"]).read_bytes()
        identity = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        assert len(data) == item["size"] and identity == item["sha"], item["path"]
    print(f"PASS {manifest}: {len(blobs)} Git blobs, {sum(i['size'] for i in blobs)} bytes")
    return tree, blobs


def verify_archive():
    tree, blobs = verify_tree("github-tree.json", "commit", DATA)
    verify_tree("measurement-source-tree.json", "measurement_source_commit", DATA / "source-measurement")
    assert not (DATA / "results").exists()
    return tree, blobs


@dataclass
class Log:
    path: Path
    kind: str
    fields: str
    records: list
    invalid: int
    digest: str

    @property
    def key(self):
        return self.path.relative_to(DATA).as_posix()

    @property
    def time(self):
        date, hms, ms = FILE_TIME.search(self.path.name).groups()
        return datetime.strptime(date + hms, "%Y%m%d%H%M%S").replace(
            microsecond=int(ms or 0) * 1000)

    def values(self, column, earliest=False):
        grouped = defaultdict(list)
        for index, *values in self.records:
            grouped[index].append(values[column])
        if earliest:
            return {index: min(values) for index, values in grouped.items()}
        return {index: values[0] for index, values in grouped.items() if len(values) == 1}


def read_log(path):
    payload = path.read_bytes()
    header, *lines = payload.decode().splitlines()
    kind, fields = HEADER[" ".join(header.split())]
    records = []
    invalid = 0
    for line in lines:
        tokens = line.split()
        if not tokens or set(line.strip()) == {"-"}:
            continue
        if kind == "e2e" and tokens[-1] == "ms":
            tokens.pop()
        try:
            index = int(tokens[0])
            values = tuple(float(token.removesuffix("ms")) for token in tokens[1:])
            if (len(values) != len(fields.split()) - 1 or not all(map(np.isfinite, values))
                    or (kind == "e2e" and values[0] < 0)):
                raise ValueError("invalid measurement row")
            records.append((index, *values))
        except ValueError:
            invalid += 1
    return Log(path, kind, fields, records, invalid, sha256(payload).hexdigest())


def time_delta(client, server, offset=0):
    return (server.time - client.time).total_seconds() - 3600 * offset


def pair_times(left, right, limit, offset=0):
    """Maximize chronological one-to-one matches, then minimize total distance."""
    @lru_cache(None)
    def best(i, j):
        if i == len(left) or j == len(right):
            return (0, 0.0, ())
        result = max(best(i + 1, j), best(i, j + 1))
        delta = abs(time_delta(left[i], right[j], offset))
        if delta <= limit:
            count, score, pairs = best(i + 1, j + 1)
            result = max(result, (count + 1, score - delta, ((i, j), *pairs)))
        return result

    _, _, pairs = best(0, 0)
    return {left[i].key: right[j] for i, j in pairs}


@dataclass
class Condition:
    key: tuple
    frames: dict
    joins: list
    process: list
    inference: list
    notes: list


def read_conditions(logs):
    by_folder = defaultdict(list)
    for log in logs:
        by_folder[log.path.parent].append(log)
    conditions = {}
    join_audit = []
    for folder, clients in sorted(by_folder.items()):
        if clients[0].kind != "e2e":
            continue
        _, study, app, city, label = folder.relative_to(DATA).parts
        condition = label.removeprefix("result-")
        key = (study, app, city, condition)
        related = [log for p in (folder.with_name(f"result-process-{condition}"),
                                  folder.with_name(f"results-process-{condition}"))
                   for log in by_folder[p]]
        servers = sorted((log for log in related if log.kind == "process"), key=lambda x: x.time)
        yolo = sorted((log for log in related if log.kind == "inference"), key=lambda x: x.time)
        clients.sort(key=lambda x: x.time)
        offset = SETTINGS["nanjing_server_minus_client_hours"] if city == "Nanjing" else 0
        pairs = pair_times(clients, servers, SETTINGS["max_app_log_start_delta_seconds"], offset)
        yolo_pairs = pair_times(clients, yolo, SETTINGS["max_yolo_log_start_delta_seconds"], offset)
        processing_column = 0 if app == "ar" else 2
        output = Condition(
            key, {}, [],
            [value for log in servers for value in log.values(processing_column).values()],
            [value for log in yolo for value in log.values(0).values()],
            [],
        )
        if condition == "busy":
            output.notes.append("E2E only; pipeline output stream unknown"
                                if app == "ss" else "E2E folder label AR; adjacent pipeline logs lack YOLO timings and stream metadata")
        for client in clients:
            e2e = client.values(0, earliest=True)
            output.frames[client.key] = e2e
            server = pairs.get(client.key)
            infer = yolo_pairs.get(client.key)
            proc = server.values(processing_column) if server else {}
            yolo_ms = infer.values(0) if infer else {}
            common = sorted(e2e.keys() & proc.keys())
            negative = sum(proc[idx] > e2e[idx] for idx in common)
            # The YOLO index is an internal zero-based counter, unlike the RTP frame ID.
            can_join_infer = (bool(proc and yolo_ms) and
                              set(proc) == set(range(1, len(proc) + 1)) and
                              set(yolo_ms) == set(range(len(proc))) and
                              all(proc[i] >= yolo_ms[i - 1] - 0.01 for i in proc))
            joined = [(e2e[i], proc[i], e2e[i] - proc[i], yolo_ms[i - 1] if can_join_infer else None)
                      for i in common if proc[i] <= e2e[i]]
            output.joins.extend(joined)
            join_audit.append(dict(
                client=client.key, processing=server.key if server else "",
                inference=infer.key if infer else "",
                processing_delta_s=time_delta(client, server, offset) if server else None,
                inference_delta_s=time_delta(client, infer, offset) if infer else None,
                e2e_n=len(e2e), processing_n=len(proc), inference_n=len(yolo_ms),
                common_id_n=len(common), negative_network_n=negative,
                negative_network_slo_miss_n=sum(proc[i] > e2e[i] > SLO[app] for i in common),
                usable_join_n=len(joined),
                usable_inference_join_n=sum(row[3] is not None for row in joined),
            ))
        conditions[key] = output
    write_csv("join_audit.csv", join_audit)
    return conditions


def summary(prefix, values):
    return {f"{prefix}_n": len(values), **{
        f"{prefix}_p{percentile}_ms": round(float(np.percentile(values, percentile)), 6)
        if len(values) else None for percentile in (50, 95, 99)
    }}


def attribution(misses, slo, median_processing, median_network):
    categories = Counter((median_processing + net <= slo, proc + median_network <= slo)
                         for proc, net in misses)
    return {f"{name}_{suffix}": value for name, count in (
        ("compute_only", categories[True, False]), ("network_only", categories[False, True]),
        ("both", categories[True, True]), ("neither", categories[False, False]),
        ("compute_fixable_incl_both", categories[True, False] + categories[True, True]),
        ("network_fixable_incl_both", categories[False, True] + categories[True, True]),
    ) for suffix, value in (("n", count), ("pct", pct(count, len(misses))))}


def decompose(conditions):
    rows = []
    for key, condition in sorted(conditions.items()):
        study, app, city, tier = key
        latency = [delay for frames in condition.frames.values() for delay in frames.values()]
        slo = SLO[app]
        miss = sum(delay > slo for delay in latency)
        span = sum(max(frames) - min(frames) + 1 for frames in condition.frames.values() if frames)
        reference = conditions[study, app, city, "nostress"].joins
        median_processing = float(np.median([row[1] for row in reference])) if reference else None
        median_network = float(np.median([row[2] for row in reference])) if reference else None
        joined_misses = [(proc, net) for delay, proc, net, _ in condition.joins if delay > slo]
        row = dict(
            study=study, app=app, city=city, condition=tier, slo_ms=slo,
            runs=len(condition.frames), met_n=len(latency) - miss, miss_n=miss,
            miss_pct=pct(miss, len(latency)), exactly_at_slo_n=sum(delay == slo for delay in latency),
            within_observed_id_span_n=span,
            missing_inside_span_n=span - len(latency),
            miss_pct_if_missing_inside_span_miss=pct(miss + span - len(latency), span),
            joined_n=len(condition.joins), attributable_miss_n=len(joined_misses),
            unattributed_miss_n=miss-len(joined_misses), reference_joined_n=len(reference),
            reference_processing_median_ms=median_processing, reference_network_median_ms=median_network,
            notes="; ".join(condition.notes),
        )
        if reference and joined_misses:
            row |= attribution(joined_misses, slo, median_processing, median_network)
            joint = len(joined_misses) * int(median_processing + median_network <= slo)
            row |= dict(joint_replacement_n=joint, joint_replacement_pct=pct(joint, len(joined_misses)))
        assert len(condition.joins) <= len(latency)
        assert sum(row.get(f"{name}_n", 0) for name in ("compute_only", "network_only", "both", "neither")) == len(joined_misses)
        row |= summary("e2e", latency)
        row |= summary("processing", [record[1] for record in condition.joins])
        row |= summary("network", [record[2] for record in condition.joins])
        row |= summary("inference_joined", [record[3] for record in condition.joins if record[3] is not None])
        row |= summary("processing_unpaired_or_paired", condition.process)
        row |= summary("inference_unpaired_or_paired", condition.inference)
        rows.append(row)
    write_csv("decomposition.csv", rows)
    return rows


def busy_pipeline_sensitivity(logs, conditions):
    """Score every compatible output separately, without asserting its client identity."""
    rows = []
    for log in logs:
        if log.kind != "pipeline":
            continue
        _, study, app, city, label = log.path.relative_to(DATA).parts[:-1]
        condition = label.removeprefix("result-process-")
        busy = conditions[study, app, city, condition]
        reference = conditions[study, app, city, "nostress"].joins
        ref_proc = float(np.median([record[1] for record in reference]))
        ref_net = float(np.median([record[2] for record in reference]))
        clients = [client for client in logs if client.key in busy.frames
                   and abs(time_delta(client, log)) <= SETTINGS["max_app_log_start_delta_seconds"]]
        assert len(clients) == 1, log.key
        client, = clients
        latency = busy.frames[client.key]
        processing = log.values(3)
        common = sorted(latency.keys() & processing.keys())
        valid = [(latency[i], processing[i], latency[i] - processing[i])
                 for i in common if 0 <= processing[i] <= latency[i]]
        misses = [(proc, net) for e2e, proc, net in valid if e2e > SLO[app]]
        rows.append(dict(
            study=study, app_folder=app, city=city, condition=condition,
            client=client.key, pipeline=log.key, log_start_delta_s=time_delta(client, log),
            e2e_total_n=len(latency), e2e_total_miss_n=sum(x > SLO[app] for x in latency.values()),
            shared_unique_id_n=len(common), invalid_residual_n=len(common)-len(valid),
            attributable_miss_n=len(misses), slo_ms=SLO[app],
            reference_processing_median_ms=ref_proc, reference_network_median_ms=ref_net,
            **summary("e2e", [x[0] for x in valid]), **summary("processing", [x[1] for x in valid]),
            **summary("network", [x[2] for x in valid]), **attribution(misses, SLO[app], ref_proc, ref_net),
        ))
    write_csv("busy_pipeline.csv", rows)
    return rows

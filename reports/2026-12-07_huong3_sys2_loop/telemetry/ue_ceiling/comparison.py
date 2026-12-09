"""Paired episode bootstrap and label-shuffle controls for the RSRP probe."""
from collections import Counter
import json
from pathlib import Path
from random import Random
from statistics import quantiles

from score_ue import NATIVE, ROOT, dataset, read_features
from capture import sha256

BOOTSTRAPS = 4000
SHUFFLES = 1000
SEED = 739307


def ranked_groups(scores):
    groups = {}
    for i, score in enumerate(scores):
        groups.setdefault(score, []).append(i)
    return list(map(groups.__getitem__, sorted(groups)))


def auc(groups, labels, weights):
    total_pos = sum(w for y,w in zip(labels,weights,strict=True) if y)
    total_neg = sum(weights)-total_pos
    assert total_pos and total_neg
    prior_neg = doubles = 0
    for group in groups:
        pos = sum(weights[i] for i in group if labels[i])
        neg = sum(weights[i] for i in group if not labels[i])
        doubles += pos*(2*prior_neg+neg)
        prior_neg += neg
    return doubles/(2*total_pos*total_neg)


def ci(values):
    q = quantiles(values,n=40,method="inclusive")
    return [q[0], q[-1]]


def do_test(rows,name):
    values = {"rsrp_min20_reportlag10": [row["ue"]["rsrp_w",20]["min"] for row in rows],
              "mcs_mean40": [row["features"][40]["mean_mcs"] for row in rows],
              "planned_rate_low_is_valid": [-row["rate"] for row in rows]}
    groups = {key:ranked_groups(scores) for key,scores in values.items()}
    labels = [row["decisions"][name]["valid"] for row in rows]
    assert all(isinstance(label,bool) for label in labels)
    n = len(labels)
    weights = [1]*n
    observed = {key:auc(group,labels,weights) for key,group in groups.items()}
    rng = Random(SEED)
    samples = {key:[] for key in groups}
    diffs = {key:[] for key in list(groups)[1:]}
    for _ in range(BOOTSTRAPS):
        counts = Counter(rng.choices(range(n),k=n))
        w = [counts.get(i,0) for i in range(n)]
        point = {key:auc(group,labels,w) for key,group in groups.items()}
        for key,val in point.items():
            samples[key].append(val)
        for key in diffs:
            diffs[key].append(point["rsrp_min20_reportlag10"]-point[key])
    neg = {key:[] for key in groups}
    labels_copy = list(labels)
    for _ in range(SHUFFLES):
        rng.shuffle(labels_copy)
        for key,group in groups.items():
            neg[key].append(auc(group,labels_copy,weights))
    return {"observed":observed,"bootstrap_interval95":{key:ci(s) for key,s in samples.items()},
            "difference_rsrp_minus_comparator_95ci":{key:ci(s) for key,s in diffs.items()},
            "shuffled_mean":{key:sum(values)/len(values) for key,values in neg.items()},
            "shuffled_interval95":{key:ci(s) for key,s in neg.items()}}


if __name__ == "__main__":
    rows = {row["id"]:row for row in dataset(NATIVE,"cal")}
    raw = ROOT / "raw"
    for record in json.loads((raw/"manifest.json").read_text()):
        file = raw/record["telemetry"]
        assert sha256(file)==record["telemetry_sha256"]
        rows[record["id"]]["ue"] = read_features(file)
    assert len(rows)==240
    print(json.dumps({name:do_test(list(rows.values()),name) for name in ("sys1","static33")},indent=2))

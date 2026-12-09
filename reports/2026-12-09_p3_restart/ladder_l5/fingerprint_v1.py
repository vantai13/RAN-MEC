"""Fingerprint only shared v1 plans, generated inputs and scorer ingress."""

from dataclasses import asdict
from hashlib import sha256
import json

from p3m.ladder import GRIDS, PILOT_SEEDS, TRAIN_SEEDS, arm_plan
from p3m.mobility import EpisodeInputs
from runs.ladder import PILOT_CELLS, cell_id


def fingerprint(cell, seed):
    ep = EpisodeInputs(cell, seed)
    digest = sha256()
    for array in (ep.delta, ep.slow, ep.mcs, ep.capacity, *ep.rival_mcs, ep.releases,
                  ep.sizes, ep.deadlines, *ep.windows):
        digest.update(array.tobytes())
    count = 0
    for arm in ("L0", "L1", "L2", "L3", "L4", "REF"):
        for knobs in GRIDS[arm]:
            plan = arm_plan(ep, arm, knobs)
            fields = asdict(plan)
            assert fields.pop("early_freeze", None) is None
            assert fields.pop("resync", None) is None
            digest.update(json.dumps(fields, sort_keys=True).encode())
            digest.update(ep.edge_departures(plan.commit, plan.end_break).tobytes())
            digest.update(ep.ingress(plan).tobytes())
            count += 1
    return dict(cell=cell_id(cell), seed=seed, plans=count, sha256=digest.hexdigest())


for cell in PILOT_CELLS:
    for seed in (*TRAIN_SEEDS, *PILOT_SEEDS):
        print(json.dumps(fingerprint(cell, seed), sort_keys=True))

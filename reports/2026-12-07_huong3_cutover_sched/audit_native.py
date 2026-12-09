"""Independent release-to-reassembly scorer and matched guard checks."""
from hashlib import sha256
from math import comb
from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parent
MS = 1_000_000
LIMIT = 12 * MS


def audit_one(path, cutoff):
    contents = path.read_bytes()
    rows = []
    for event in csv.DictReader(contents.decode().splitlines()):
        rows.append((event['kind'], int(event['t_ns']), int(event['seq']),
                     int(event['site']), int(event['rnti']), int(event['bytes'])))
    releases = {seq: (t, site) for kind, t, seq, site, _, _ in rows if kind in ('tx', 'decline')}
    reassembly = {seq: t for kind, t, seq, _, _, _ in rows if kind == 'reassemble'}
    ing = {seq: t for kind, t, seq, _, _, _ in rows if kind == 'ing'}
    new = {seq: t for seq, (t, site) in releases.items() if 320 <= t // MS + site < 368}
    old = {seq: t for seq, (t, _) in releases.items() if t < 320 * MS}
    bg = {seq: t for kind, t, seq, _, _, _ in rows if kind == 'bg_tx' and 320 * MS <= t < 388 * MS}
    bg_rx = {seq: t for kind, t, seq, _, _, _ in rows if kind == 'bg_rx'}
    declines = {seq for kind, _, seq, _, _, _ in rows if kind == 'decline'}
    before = tuple(row for row in rows if row[1] <= cutoff and row[0] not in ('plan', 'gate', 'decision'))
    behavioral = tuple(row for row in rows if row[0] not in ('gate', 'decision'))
    gate = [(bool(seq), size) for kind, _, seq, _, _, size in rows if kind == 'gate']

    def late(origin, sinks):
        return {seq for seq, t in origin.items() if seq not in sinks or sinks[seq] - t > LIMIT}

    metrics = {'offered': len(new), 'declined': len(declines), 'late_app': len(late(new, reassembly)),
               'late_rlc': len(late({seq: ing.get(seq, t) for seq, t in new.items()}, reassembly)),
               'bg_rx': sum(320 * MS <= t < 388 * MS for t in bg_rx.values()),
               'bg_late': len(late(bg, bg_rx)), 'old_late': late(old, reassembly)}
    assert declines <= set(new) and not declines.intersection(reassembly)
    return metrics, releases, gate, before, behavioral, sha256(contents).hexdigest()


def sign_p(wins, losses):
    d = wins + losses
    return sum(comb(d, k) for k in range(wins, d + 1)) / 2**d


def verify(branch):
    data = ROOT / branch
    manifest = json.loads((data / 'truth/manifest.json').read_text())
    scored = {(r['id'], r['arm']): r for line in (data / 'truth/scored.jsonl').open()
              for r in [json.loads(line)]}
    index = {}
    status = {}
    gated_open = {}
    for record in manifest:
        key = record['id'], record['arm']
        metrics, release, gate, before, behavioral, digest = audit_one(data / record['path'], 331_220_000 if branch == 'expiry' else 320 * MS)
        assert digest == record['sha256']
        expected = scored[key]
        for k, value in metrics.items():
            assert value == (set(expected[k]) if k == 'old_late' else expected[k]), (key, k)
        index[key] = dict(metrics, release=release, before=before, behavioral=behavioral)
        status[key] = 20 * metrics['late_app'] <= metrics['offered']
        assert status[key] == expected['compliant']
        if record['arm'].startswith(('gated', 'delayed')):
            assert len(gate) == 1
            open_, size = gate[0]
            assert open_ == (size >= 10_000)
            assert index[record['id'], 'stock']['before'] == before
            assert index[record['id'], 'stock']['release'] == release
            if not open_:
                assert index[record['id'], 'stock']['behavioral'] == behavioral
            assert gated_open.setdefault(record['id'], open_) == open_

    compare = {}
    arms = sorted({a for _, a in index})
    cohorts = sorted({i for i, _ in index})
    for arm in arms:
        for other in arms:
            if arm == other:
                continue
            samples = [(status[i, arm], status[i, other]) for i in cohorts]
            wins = samples.count((True, False))
            losses = samples.count((False, True))
            comparison = {'wins': wins, 'losses': losses, 'p_one_sided': sign_p(wins, losses)}
            bg_delta = [index[i, arm]['bg_late'] - index[i, other]['bg_late'] for i in cohorts]
            comparison['bg_miss_diff'] = {'fewer': sum(x < 0 for x in bg_delta),
                                          'more': sum(x > 0 for x in bg_delta),
                                          'same': bg_delta.count(0), 'min': min(bg_delta), 'max': max(bg_delta)}
            compare[f'{arm} vs {other}'] = comparison
    return {'validated_episode_arms': len(index), 'activated': sum(gated_open.values()),
            'closed': len(gated_open) - sum(gated_open.values()), 'paired': compare}


if __name__ == '__main__':
    print(json.dumps({branch: verify(branch) for branch in sys.argv[1:]}, indent=2))

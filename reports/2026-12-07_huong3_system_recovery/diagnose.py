"""Match packet stages and per-slot grant events on already opened panels."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent / '2026-12-07_huong3_cutover_sched'
MS = 1_000_000
D = 12 * MS


def load(path):
    stages = defaultdict(dict)
    pieces = defaultdict(list)
    grants = defaultdict(list)
    for r in csv.DictReader(path.open()):
        k = r['kind']
        t, seq, role, size = (int(r[c]) for c in ('t_ns', 'seq', 'site', 'bytes'))
        if k in ('tx', 'decline', 'ing', 'reassemble', 'drop'):
            stages[seq][k] = t
        elif k == 'piece':
            pieces[seq].append((t, size))
        elif k in ('dci_new', 'dci_retx', 'prb_new', 'prb_retx') and role == 0:
            grants[t].append((k, size))
    for seq, masks in pieces.items():
        stages[seq].update(first=masks[0][0], last=masks[-1][0], pieces=masks)
    return stages, grants


def classify(stock, policy, release):
    if 'last' not in policy:
        return 'no_MAC_submission'
    if 'reassemble' not in policy:
        return 'no_RLC_reassembly'
    if policy['last'] > release + D:
        return 'MAC_submission_after_deadline'
    stock_pre = stock['last'] - stock['ing']
    policy_pre = policy['last'] - policy['ing']
    stock_tail = stock['reassemble'] - stock['last']
    policy_tail = policy['reassemble'] - policy['last']
    if policy_tail - stock_tail > policy_pre - stock_pre:
        return 'mostly_after_MAC_submission'
    return 'mostly_through_MAC_submission'


def analyze(branch, policy):
    folder = PARENT / branch
    rows = json.loads((folder/'truth/manifest.json').read_text())
    stock = {r['id']: r for r in rows if r['arm'] == 'stock'}
    metrics = Counter()
    examples = []
    heavy_lates = Counter()
    for r in rows:
        if r['arm'] != policy:
            continue
        base, base_grants = load(folder / stock[r['id']]['path'])
        treat, treat_grants = load(folder / r['path'])
        for seq, b in base.items():
            release = b.get('tx')
            if release is None:
                continue
            a = treat[seq]
            assert a.get('tx', a.get('decline')) == release
            if release >= 320 * MS:
                if r['prefill'] == 2 and a.get('reassemble', float('inf')) > release + D:
                    if 'decline' in a:
                        heavy_lates['decline'] += 1
                    elif release < 331_220_001:
                        heavy_lates['offered_before_old_expiry'] += 1
                    else:
                        heavy_lates['offered_after_old_expiry'] += 1
                continue
            if b.get('reassemble', float('inf')) > release + D or a.get('reassemble', float('inf')) <= release + D:
                continue
            label = classify(b, a, release)
            metrics[label] += 1
            metrics['same_MAC_last'] += b.get('last') == a.get('last')
            metrics['reversal'] += 1
            def between(grants, stage):
                return {t: g for t,g in grants.items() if stage.get('first', release) - 2*MS <= t <= release+D+8*MS}
            examples.append({'id':r['id'],'seed':r['ns3_run'],'distance':r['distance'],
                'background':r['background'],'prefill':r['prefill'],'seq':seq,'classification':label,
                'stock':b,'treat':dict(a),'stock_grants':between(base_grants,b),'treat_grants':between(treat_grants,a)})
    return {'metrics':metrics,'heavy_new_miss':heavy_lates,'reversals':examples}


if __name__ == '__main__':
    print(json.dumps({b:analyze(b,a) for b,a in [
        ('shared', 'spare_burst7'),('gated','gated_burst7'),('expiry','delayed_burst7')]},indent=2))

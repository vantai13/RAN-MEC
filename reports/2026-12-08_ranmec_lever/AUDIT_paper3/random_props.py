"""Random search for counterexamples to Prop. 1 (soundness), Prop. 2 (monotonicity),
the block-lift floor (eq. block_lift) and the exact cohort identity (eq. exactcohort).

Usage: python3 -I random_props.py [n_trials]
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from p1_oracle_check import certificate, fifo_misses  # auditor's own code


def workload_exact(a, s, q0):
    X, q = [], q0
    for t in range(len(a)):
        X.append(q + a[t])
        q = max(q + a[t] - s[t], 0)
    return X


def closed_form_X(a, s, q0, t):
    A = lambda u, v: sum(a[u:v])
    S = lambda u, v: sum(s[u:v])
    best = q0 + A(0, t + 1) - S(0, t)
    for u in range(t + 1):
        best = max(best, A(u, t + 1) - S(u, t))
    return best


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(20261208)
    bad = {'sound': 0, 'mono': 0, 'X': 0, 'cohort': 0, 'block': 0}
    examples = {}
    for trial in range(n):
        T = rng.randint(2, 5)
        D = rng.randint(1, 3)
        peaks = [rng.randint(0, 3) for _ in range(T)]
        r, b = rng.randint(0, 3), rng.randint(0, 4)
        qmax = rng.randint(0, 3)
        nsvc = T + D - 1
        base = [rng.randint(0, 3) for _ in range(nsvc + 3)]
        radius = rng.randint(0, 1)
        J = range(-radius, radius + 1)
        prof = {j: [base[min(max(i - j, 0), len(base) - 1)] for i in range(nsvc + 1)] for j in J}
        Cf = lambda u, v: min(sum(peaks[u:v]), r * (v - u) + b)
        feas = []
        for a in itertools.product(*[range(p + 1) for p in peaks]):
            if all(sum(a[u:v]) <= Cf(u, v) for u in range(T) for v in range(u + 1, T + 1)):
                feas.append(list(a))
        U = max(certificate(Cf, T, D, qmax, prof[j]) for j in J)
        # soundness against every feasible arrival, every offset, every q0<=qmax, service >= floor
        for a in feas:
            for j in J:
                for q0 in range(qmax + 1):
                    s = [x + rng.randint(0, 1) for x in prof[j]]
                    m = fifo_misses(a, s, q0, D)
                    if m > U:
                        bad['sound'] += 1
                        examples.setdefault('sound', (T, D, peaks, r, b, qmax, base, a, j, q0, s, m, U))
                    # identities
                    X = workload_exact(a, s, q0)
                    for t in range(T):
                        if X[t] != closed_form_X(a, s, q0, t):
                            bad['X'] += 1
                    mc = sum(min(a[t], max(X[t] - sum(s[t:t + D]), 0)) for t in range(T))
                    if mc != m:
                        bad['cohort'] += 1
                        examples.setdefault('cohort', (a, s, q0, D, mc, m))
        # monotonicity: tighten one ingredient
        peaks2 = [max(0, p - rng.randint(0, 1)) for p in peaks]
        Cf2 = lambda u, v: min(sum(peaks2[u:v]), r * (v - u) + b)
        prof2 = {j: [x + rng.randint(0, 1) for x in prof[j]] for j in J}
        q2 = max(0, qmax - rng.randint(0, 1))
        J2 = [0] if rng.random() < 0.5 else list(J)
        U2 = max(certificate(Cf2, T, D, q2, prof2[j]) for j in J2)
        if U2 > U:
            bad['mono'] += 1
            examples.setdefault('mono', (U, U2))
        # block lift: random blocks with caps; check S(I) <= min over feasible caps of sum in I
        H = 6
        h = [rng.randint(0, 3) for _ in range(H)]
        blocks = [(0, 3), (3, 6)]
        g = {W: rng.randint(0, sum(h[W[0]:W[1]])) for W in blocks}
        for u in range(H):
            for v in range(u + 1, H + 1):
                I = set(range(u, v))
                lift = sum(max(g[W] - sum(h[i] for i in range(*W) if i not in I), 0) for W in blocks)
                # brute-force minimum service in I over all feasible s
                best = None
                for s in itertools.product(*[range(x + 1) for x in h]):
                    if all(sum(s[W[0]:W[1]]) >= g[W] for W in blocks):
                        val = sum(s[i] for i in I)
                        best = val if best is None else min(best, val)
                if lift != best:
                    bad['block'] += 1
                    examples.setdefault('block', (h, g, u, v, lift, best))
    print('trials', n, 'violations', bad)
    for k, v in examples.items():
        print(k, v)


if __name__ == '__main__':
    main()

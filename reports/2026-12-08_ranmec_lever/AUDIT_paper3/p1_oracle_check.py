"""Independent re-implementation of the FIFO certificate, exact robust oracle and realized
misses for the v07 controlled panel (P1), using only the inputs stored in raw.jsonl.

Usage: python3 -I p1_oracle_check.py /path/to/2026-12-07_huong3_p1/raw.jsonl
Shift convention: floor index clipped to [0, len-1] (edge extension, as in P1 DESIGN.md).
Both shift directions are evaluated because J is symmetric.
"""
import itertools
import json
import sys


def fifo_misses(arrivals, service, q0, D):
    """Packet-level FIFO: q0 non-eligible packets first; packet late if not served by end of t+D-1."""
    queue = [None] * q0           # None = initial backlog packet
    late = 0
    T = len(arrivals)
    horizon = T + D - 1
    for t in range(horizon):
        if t < T:
            queue.extend([t] * arrivals[t])
        cap = service[t] if t < len(service) else 0
        served, queue = queue[:cap], queue[cap:]
        # any eligible packet whose deadline slot t+D-1 == t and still queued is late
        late += sum(1 for x in queue if x is not None and x + D - 1 == t)
    return late


def shifted(floor, j, n):
    return [floor[min(max(i - j, 0), len(floor) - 1)] for i in range(n)]


def certificate(Cfun, T, D, qmax, ell):
    # interval closure of C
    C = {}
    for length in range(1, T + 1):
        for u in range(0, T - length + 1):
            v = u + length
            best = Cfun(u, v)
            for w in range(u + 1, v):
                best = min(best, C[(u, w)] + C[(w, v)])
            C[(u, v)] = best
    L = [0]
    for x in ell:
        L.append(L[-1] + x)
    z = []
    for t in range(T):
        Q = qmax + C[(0, t + 1)] - L[t]
        for u in range(0, t + 1):
            Q = max(Q, C[(u, t + 1)] - L[t] + L[u])
        z.append(min(C[(t, t + 1)], max(Q - (L[t + D] - L[t]), 0)))
    U = [0] + [None] * T
    for v in range(1, T + 1):
        U[v] = min(U[u] + min(C[(u, v)], sum(z[u:v])) for u in range(v))
    return U[T]


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    stats = dict(rows=0, realized_misses_match=0, compliant=0, exact_ratio_approve=0,
                 exact_count_approve=0, full_cert_approve=0, worst_match=0, full_bound_match=0,
                 gap_realized_worst=0.0, gap_worst_full=0.0, false_approvals=0)
    mism = []
    for r in rows:
        T, D, q = len(r['arrivals']), r['deadline_slots'], r['backlog']
        peaks = r['peaks']
        nsvc = T + D - 1
        actual = fifo_misses(r['arrivals'], r['actual_service'], q, D)
        stats['rows'] += 1
        stats['realized_misses_match'] += actual == r['actual_misses']
        N = sum(r['arrivals'])
        comp = 20 * actual <= N
        stats['compliant'] += comp

        def Cfun(u, v):
            return min(sum(peaks[u:v]), 2 * (v - u) + 3)
        J = range(-r['clock_radius'], r['clock_radius'] + 1)
        # enumerate feasible arrivals
        feas = []
        for a in itertools.product(*[range(p + 1) for p in peaks]):
            if sum(a) < r['n_min']:
                continue
            ok = True
            for u in range(T):
                s = 0
                for v in range(u + 1, T + 1):
                    s += a[v - 1]
                    if s > 2 * (v - u) + 3:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                feas.append(a)
        worst_m, worst_r = 0, 0.0
        bounds = []
        for j in J:
            ell = shifted(r['floor'], j, nsvc + 1)
            for a in feas:
                m = fifo_misses(list(a), ell, q, D)
                worst_m = max(worst_m, m)
                worst_r = max(worst_r, m / sum(a))
            bounds.append(certificate(Cfun, T, D, q, ell))
        U = max(bounds)
        stats['worst_match'] += worst_m == r['worst_misses']
        stats['full_bound_match'] += U == r['uncompressed_bound']
        if worst_m != r['worst_misses'] or U != r['uncompressed_bound']:
            mism.append((r['id'], worst_m, r['worst_misses'], U, r['uncompressed_bound']))
        thr = 0.05 * r['n_min']
        if comp:
            stats['exact_ratio_approve'] += worst_r <= 0.05
            stats['exact_count_approve'] += worst_m <= thr
            stats['full_cert_approve'] += U <= thr
            stats['gap_realized_worst'] += worst_m - actual
            stats['gap_worst_full'] += U - worst_m
        else:
            stats['false_approvals'] += U <= thr
    c = stats['compliant']
    stats['gap_realized_worst'] /= c
    stats['gap_worst_full'] /= c
    stats['mismatches_first10'] = mism[:10]
    stats['n_mismatch'] = len(mism)
    print(json.dumps(stats, indent=1))


if __name__ == '__main__':
    main()

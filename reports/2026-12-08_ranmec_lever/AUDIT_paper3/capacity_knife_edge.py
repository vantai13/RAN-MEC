"""Offered load vs protected-bearer capacity in the v07 native LTE panels.

Reads the TBS table from the ns-3 source (lte-amc.cc) by text parsing; no ns-3 run.
Usage: python3 -I capacity_knife_edge.py /path/to/ns-3-dev/src/lte/model/lte-amc.cc
"""
import re
import sys


def load_tables(path):
    src = open(path).read()
    m = re.search(r'McsToItbsDl\[29\]\s*=\s*\{([^}]*)\}', src)
    itbs = [int(x) for x in re.findall(r'-?\d+', m.group(1))]
    start = src.index('TransportBlockSizeTable[110][27]')
    body = src[start:]
    body = body[body.index('{') + 1:]
    rows = re.findall(r'\{([^{}]*)\}', body)[:110]
    table = [[int(x) for x in re.findall(r'\d+', r)] for r in rows]
    return itbs, table


def tbs_bytes(itbs, table, mcs, nprb):
    return table[nprb - 1][itbs[mcs]] // 8


def main():
    itbs, table = load_tables(sys.argv[1])
    mcs = 28
    cases = {
        'stock RR, 2 active UEs (8 RBG = 24 PRB)': 24,
        'spare partial RBG (24+2 = 26 PRB)': 26,
        'spare + 1 loaned RBG (29 PRB)': 29,
        'spare + 4 loaned RBG (38 PRB)': 38,
        'stock RR, protected alone (16 RBG = 48 PRB)': 48,
        'all 50 PRB': 50,
        'competitor left with 4 RBG (12 PRB)': 12,
    }
    print('TBS bytes at MCS 28:')
    caps = {}
    for k, n in cases.items():
        caps[k] = tbs_bytes(itbs, table, mcs, n)
        print(f'  {k:48s} {caps[k]:6d}')
    sdu = 530  # bytes at RLC ingress per 500-B UDP packet (native_results.tex:3)
    print('\nProtected offered load (RLC bytes per ms) vs capacity:')
    c24 = caps['stock RR, 2 active UEs (8 RBG = 24 PRB)']
    c26 = caps['spare partial RBG (24+2 = 26 PRB)']
    for rate in (3, 4, 5):
        base = rate * sdu
        burst = (rate + 3) * sdu
        print(f'  rate {rate}: base {base} B/ms = {base / c24:.3f} of 24-PRB cap, {base / c26:.3f} of 26-PRB cap;'
              f' burst {burst} B/ms = {burst / c24:.3f}/{burst / c26:.3f};'
              f' drain after burst {c24 - base:+d} (24 PRB) vs {c26 - base:+d} B/ms (26 PRB)')
    # Burst excess and prefill backlog
    print('\nBacklog injected per episode (bytes):')
    for rate in (3, 4, 5):
        excess = 8 * 3 * sdu
        for prefill, pk in ((0, 0), (1, 8), (2, 32)):
            b0 = pk * sdu
            print(f'  rate {rate} prefill {prefill}: burst excess {excess}, initial extra {b0};'
                  f' queueing delay at 24 PRB if all queued: {(excess + b0) / c24:.1f} ms,'
                  f' at 26 PRB: {(excess + b0) / c26:.1f} ms')
    print('\n7 declined packets remove', 7 * sdu, 'bytes =', round(7 * sdu / c24, 2), 'ms of 24-PRB service')
    print('Cohort sizes: rate r -> 48 r + 24 =', [48 * r + 24 for r in (3, 4, 5)],
          '; 5% budget =', [int((48 * r + 24) * 0.05) for r in (3, 4, 5)], 'misses (7 may be declines)')
    print('2 spare PRB as share of the 24-PRB allocation: %.1f%%' % (100 * (c26 - c24) / c24))


if __name__ == '__main__':
    main()

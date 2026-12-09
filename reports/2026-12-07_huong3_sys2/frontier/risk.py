"""Exact binomial intervals and one joint split-conformal rank."""
from fractions import Fraction
from math import ceil, comb


def conformal(scores, alpha):
    rank = ceil((len(scores) + 1) * (1 - alpha))
    scores = sorted(scores)
    return rank, scores[rank - 1] if rank <= len(scores) else float("inf")


def binomial_ge(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n-i) for i in range(k, n + 1))


def invert_tail(k, n, target):
    lo, hi = 0.0, 1.0
    for _ in range(55):
        mid = (lo + hi) / 2
        if binomial_ge(k, n, mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def binomial_interval(k, n, confidence=Fraction(19, 20)):
    assert 0 <= k <= n
    if not n:
        return None
    tail = float((1 - confidence) / 2)
    lower = invert_tail(k, n, tail) if k else 0.0
    upper = 1 - invert_tail(n-k, n, tail) if k < n else 1.0
    return [lower, upper]

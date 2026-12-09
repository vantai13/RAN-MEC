"""Small exhaustive checks using independent enumeration and cohort arithmetic."""

import itertools
import unittest
from fractions import Fraction

import p1
from experiment_v2 import cohort_misses, raw_arrival_envelope, shifted


class OracleTests(unittest.TestCase):
    def test_hand_cases(self):
        self.assertEqual(p1.packet_misses((2, 0, 0), (1, 0, 1), 0, 2), 1)
        self.assertEqual(p1.packet_misses((1, 0), (1, 1), 1, 1), 1)
        self.assertEqual(p1.packet_misses((0, 2), (0, 2), 0, 1), 0)

    def test_exact_against_cartesian_and_cohort_oracle(self):
        comparisons = 0
        for caps in itertools.product(range(3), repeat=4):
            arrival_bound = raw_arrival_envelope(caps, 1, 1)
            for nmin in (1, 3):
                expected = {
                    x for x in itertools.product(range(3), repeat=4) if sum(x) >= nmin and
                    all(sum(x[u:v]) <= arrival_bound[u][v] for u in range(4) for v in range(u + 1, 5))
                }
                actual = p1.feasible_arrivals(arrival_bound, nmin)
                self.assertEqual(len(actual), len(expected))
                self.assertEqual(set(actual), expected)
                if not expected:
                    continue
                for q, d in itertools.product((0, 2), (1, 2, 3)):
                    floor, offsets = (2, 1, 0, 2, 2, 1), (-1, 0, 1)
                    scores = [(cohort_misses(a, shifted(floor, j), q, 4, d), sum(a))
                              for a, j in itertools.product(expected, offsets)]
                    worst, _, ratio = p1.exact_oracle(actual, floor, offsets, q, d)
                    self.assertEqual(worst, max(m for m, _ in scores))
                    self.assertEqual(Fraction(ratio["misses"], ratio["count"]),
                                     max(Fraction(m, n) for m, n in scores))
                    comparisons += 1
        self.assertGreater(comparisons, 800)
        print(f"Independent exact checks on {comparisons} Cartesian-oracle comparisons")

    def test_service_and_initial_backlog_monotonicity(self):
        for a, s in itertools.product(itertools.product(range(3), repeat=3), repeat=2):
            for deadline in (1, 2):
                old = p1.packet_misses(a, (*s, 0), 1, deadline)
                for t in range(3):
                    better = tuple(x + (i == t) for i, x in enumerate(s))
                    self.assertLessEqual(p1.packet_misses(a, (*better, 0), 1, deadline), old)
                self.assertGreaterEqual(p1.packet_misses(a, (*s, 0), 2, deadline), old)

    def test_count_and_fraction_maxima_can_differ(self):
        floor = (0, 0, 2, 0, 0)
        bound = raw_arrival_envelope((1, 1, 1, 2), 1, 2)
        vectors = p1.feasible_arrivals(bound, 3)
        exact_count, count, ratio = p1.exact_oracle(vectors, floor, (0,), 0, 2)
        self.assertEqual(exact_count, 4)
        self.assertEqual(Fraction(count["misses"], count["count"]), Fraction(4, 5))
        self.assertEqual(Fraction(ratio["misses"], ratio["count"]), 1)
        self.assertLess(ratio["misses"], exact_count)



if __name__ == "__main__":
    unittest.main()

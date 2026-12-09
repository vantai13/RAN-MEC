import itertools
import random
import unittest
from fractions import Fraction

import numpy as np

from core import bound, decoded, fast_profile, grid, matrix, p1, profiles, split_for_budget, wire_bytes, witness
from denominator import worst_by_volume
from run_p4 import encoded_optima


class ExperimentTests(unittest.TestCase):
    def test_certificate_kernel_and_witness(self):
        rng = random.Random(7412001)
        for n, deadline, radius in itertools.product((2, 4, 10, 48), (1, 3), (0, 1, 2)):
            peaks = tuple(rng.randrange(10) for _ in range(n))
            floor = tuple(rng.randrange(9) for _ in range(n + deadline - 1))
            initial = rng.randrange(5)
            arr = matrix(peaks, 3, 5)
            ref = p1.certify(arr, floor, radius, initial, deadline)
            self.assertEqual(bound(np.array(arr), np.asarray(floor), radius, initial, deadline), ref)
            self.assertEqual(witness(arr, floor, radius, initial, deadline)["bound"], ref)

    def test_grid(self):
        arrivals = [matrix(p, 2, 3) for p in ((2, 4, 2), (4, 4, 2), (4, 4, 4))]
        floors = [(2, 1, 3, 3), (1, 1, 3, 3), (2, 2, 3, 3)]
        observed = grid(np.asarray(arrivals), np.asarray(floors), 1, 2, 2).tolist()
        expected = [[p1.certify(a, r, 1, 2, 2) for r in floors] for a in arrivals]
        self.assertEqual(observed, expected)

    def test_dp_matches_frozen_ties(self):
        rng = random.Random(7412002)
        for horizon in (3, 10, 17, 48, 60):
            vals = [rng.randrange(6) for _ in range(horizon)]
            events = (horizon // 3, horizon // 2)
            for c, upper in itertools.product({1, 2, horizon // 2, horizon}, (True, False)):
                profile, stops = fast_profile(vals, c, events, upper)
                expected = p1.adaptive_stops(vals, c, events, upper, horizon)
                self.assertEqual(stops, expected)
                self.assertEqual(profile, decoded(vals, expected, upper))

    def test_all_partitions_form_valid_contracts(self):
        series = (1, 2, 3, 0, 3, 1)
        for segments, upper in itertools.product(range(1, len(series) + 1), (True, False)):
            unique = profiles(series, segments, upper)
            raw = {decoded(series, (*cuts, len(series)), upper)
                   for cuts in itertools.combinations(range(1, len(series)), segments - 1)}
            self.assertEqual(set(unique), raw)
            for option in unique:
                self.assertTrue(all(a >= b if upper else a <= b for a, b in zip(option, series, strict=True)))

    def test_one_sided_and_joint_minima(self):
        row = next(p1.case_rows())
        arr = matrix(tuple(row["peaks"]), p1.RATE, p1.BURST)
        data = encoded_optima(row, (3, 3), arr)
        options = data["values"]
        self.assertLessEqual(options["joint"]["bound"], options["edge"]["bound"])
        self.assertLessEqual(options["joint"]["bound"], options["ran"]["bound"])
        self.assertGreaterEqual(options["joint"]["bound"], options["full"]["bound"])

    def test_budget_endpoints(self):
        self.assertIsNone(split_for_budget(48, 10, 13))
        self.assertEqual(split_for_budget(52, 10, 13), (2, 1))
        self.assertEqual(split_for_budget(64, 48, 60), (3, 3))
        self.assertEqual(wire_bytes(*split_for_budget(512, 48, 60)), 476)
        self.assertEqual(split_for_budget(256, 10, 13), (11, 13))

    def test_denominator_witness_and_explicit_packets(self):
        arr = matrix((40, 20), 60, 0)
        floor = (38, 22)
        traces = p1.feasible_arrivals(arr, 20)
        maxima, idx, js = worst_by_volume(np.asarray(traces), np.asarray(floor), 0, 0, 1, 60)
        self.assertEqual(max(maxima), 2)
        self.assertEqual(max(Fraction(m, n) for n, m in enumerate(maxima) if m >= 0), Fraction(1, 20))
        self.assertEqual(Fraction(max(maxima), 20), Fraction(1, 10))
        for n, m in enumerate(maxima):
            if m >= 0:
                self.assertEqual(p1.packet_misses(traces[idx[n]], p1.shifted(floor, js[n]), 0, 1), m)


if __name__ == "__main__":
    unittest.main()

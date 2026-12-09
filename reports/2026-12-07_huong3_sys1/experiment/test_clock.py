"""Independent integer-time checks of the bucket-to-native-opportunity reduction."""
from collections import deque
from itertools import product
import unittest

SLOT = 1_000_000


def replay(arrivals, opportunities, q0, lag, deadline):
    """FIFO releases for end-of-bucket opportunities, following actual packet timestamps."""
    q = deque([None] * q0)
    committed = []
    for t, offered in enumerate(opportunities):
        if t < len(arrivals):
            q.extend(arrivals[t])
        for _ in range(min(offered, len(q))):
            started = q.popleft()
            if started is not None:
                committed.append(((t + 1) * SLOT, started))
    late = sum(started is not None for started in q)
    late += sum(when + lag * SLOT - started > deadline * SLOT for when, started in committed)
    return late


class ClockScope(unittest.TestCase):
    def test_end_of_bucket_and_late_tie(self):
        self.assertEqual(replay([[0]], [1], 0, 3, 4), 0)
        self.assertEqual(replay([[0]], [1], 0, 3, 3), 1)
        self.assertEqual(replay([[999_999]], [1], 0, 3, 4), 0)
        self.assertEqual(replay([[999_999]], [1], 0, 3, 3), 1)

    def test_model_deadline_includes_release_alignment(self):
        for D in (8, 12, 20):
            L = D - 3
            for s in (0, 1, SLOT // 2, SLOT - 1):
                self.assertEqual(replay([[s]], [0] * (L - 1) + [1], 0, 3, D), 0)
                self.assertEqual(replay([[s]], [0] * L + [1], 0, 3, D), 1)

    def test_monotonicity_over_whole_packet_opportunities(self):
        tried = 0
        for D, q0, a, s in product((8, 12, 20), range(5), product(range(4), repeat=3), product(range(2,4), repeat=5)):
            arrivals = [[t * SLOT + j for j in range(demand)] for t, demand in enumerate(a)]
            guaranteed = replay(arrivals, [2] * D, q0, 3, D)
            over = replay(arrivals, [*s, *([2] * D)], q0, 3, D)
            self.assertLessEqual(over, guaranteed)
            tried += 1
        self.assertEqual(tried, 30720)


if __name__ == "__main__":
    unittest.main()

"""Analytic replays and executable checks of the optimistic oracle."""
import unittest

import numpy as np

from model import Frame, replay, smec_score
from nr import N_PRB, grant_table
from oracle import upper_bound


class TestReplay(unittest.TestCase):
    def setup_channel(self, value=19, users=2):
        return np.full((users, 600), value, dtype=np.int8)

    def test_one_frame(self):
        channel = self.setup_channel()
        frames = [Frame(0, 0, 0, 1000, 20, 10)]
        for policy in ("P0", "P1", "P2", "P3", "P4", "P5", "P6"):
            result = replay(policy, frames, channel, 200, 1, 20)
            self.assertEqual((result["met"], result["frames"], result["dropped"]), (1, 1, 0))
            self.assertEqual(result["miss_prbs"], 0)
        self.assertEqual(upper_bound(frames, channel, 200).met, 1)

    def test_hopeless_frame_policies(self):
        channel = self.setup_channel(value=0)
        frames = [Frame(0, 0, 0, 100000, 20, 10)]
        keep = replay("P1", frames, channel, 200, 1, 20)
        drop = replay("P3", frames, channel, 200, 1, 20)
        cost = replay("P5", frames, channel, 200, 1, 20)
        session = replay("P4", frames, channel, 200, 1, 20)
        self.assertGreater(keep["miss_prbs"], 0)
        for result in (drop, cost, session):
            self.assertEqual((result["dropped"], result["miss_prbs"]), (1, 0))
        self.assertEqual(upper_bound(frames, channel, 200).met, 0)

    def test_no_reencode_of_pending_frame(self):
        channel = self.setup_channel(value=3)
        frames = [Frame(0, 0, 0, 100000, 20, 10), Frame(1, 0, 30, 1000, 20, 10)]
        result = replay("P6", frames, channel, 200, 1, 20, k=1, keep_raw=True)
        self.assertEqual([row["bytes_saved"] for row in result["requests"]], [0, 500])

    def test_exact_oracle_milp(self):
        channel = self.setup_channel(value=19, users=4)
        table = grant_table(1)[19]
        upper = max((table[p] + p - 1) // p for p in range(1, N_PRB + 1))
        # Three jobs individually fit the single eligible slot (slot 7).
        # Only one fits jointly, because each demands more than half the slot.
        derived = [Frame(i, i, 0, upper * (N_PRB // 2 + 1), 96, 0) for i in range(3)]
        result = upper_bound(derived, channel, 200)
        self.assertEqual((result.met, result.individually_feasible, result.method), (1, 3, "milp"))
        self.assertEqual(upper_bound(derived, channel, 200, half_size=True).met, 3)

    def test_past_deadline_ordering(self):
        self.assertGreater(smec_score(-2, True), smec_score(-1, True))
        self.assertGreater(smec_score(-1, True), smec_score(0, True))
        self.assertGreater(smec_score(20, True), smec_score(21, True))
        self.assertEqual(smec_score(-2, False), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

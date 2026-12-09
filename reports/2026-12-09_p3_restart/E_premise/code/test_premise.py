import math
import unittest

from premise import (CONFIG, UE, Job, advance, ctho, fifo_end, link_rate, new_job, oracle,
                     sample, simulate)
from score import decision


class PremiseChecks(unittest.TestCase):
    def test_pallas_single_ue_held_out(self):
        # Calibrate T0 from Sec. 6.3 (3000 tokens), check Fig. 8(a) (2000 tokens).
        model = CONFIG["models"]["Qwen3-14B"]
        user = UE(6, 2000, 6, 0, 6, False, 10)
        result = simulate([user], model, link_rate(1, model), "P2", True)
        value = result[0][0] * 1000
        print(f"Fig. 8(a) K=1 target 237 ms, model {value:.4f} ms")
        self.assertLess(abs(value / 237 - 1), .1)

    def test_fluid_suffix_is_throttled(self):
        job = new_job(0, 0, 1, 0, 0, 10)
        advance({0: job}, 0, 1, 100, 4)
        self.assertAlmostEqual(job.pending, 6)
        job.growth = 0
        job.stopped = True
        advance({0: job}, 1, math.inf, 100, 4)
        self.assertAlmostEqual(job.finished, 2.5)
        self.assertAlmostEqual(job.sent, 10)

    def test_equal_share_redistributes_immediately(self):
        jobs = {0: Job(0, 1, 0, 0, 0, 0, 0, stopped=True),
                1: Job(0, 4, 0, 0, 0, 0, 0, stopped=True)}
        advance(jobs, 0, math.inf, 100, 2, equal=True)
        self.assertAlmostEqual(jobs[0].finished, 1)
        self.assertAlmostEqual(jobs[1].finished, 2.5)

    def test_ctho_idle_gap(self):
        releases, work = [0, 10], [1, 5]
        self.assertEqual(fifo_end(releases, work, 1), [1, 15])
        prefix_bound = max(work[0], sum(work) - 10)
        self.assertEqual(prefix_bound, 1)
        self.assertEqual(max(c - r for c, r in zip(fifo_end(releases, work, 1), releases)), 5)

    def test_wrong_target_waste_and_oracle_floor(self):
        model = CONFIG["models"]["Llama-3-8B"]
        rate = link_rate(0.5, model)
        users = [UE(6, 2000, 1, 5.9, 6, True, 10)]
        uncertain = simulate(users, model, rate, "P3")
        known = simulate(users, model, rate, "P3", True)
        self.assertGreater(uncertain[0][1], 0)
        self.assertEqual(known[0][1], 0)
        result, _, certified = oracle(users, model, rate, [25], [uncertain, known])
        self.assertTrue(certified)
        self.assertAlmostEqual(result[0][0], model["activation_s"])

    def test_pairing_and_finite(self):
        users = sample(4, "100", 9)
        self.assertEqual(users, sample(4, "100", 9))
        model = CONFIG["models"]["Qwen3-14B"]
        rate = link_rate(0.1, model)
        arms = [ctho(users, model, rate), simulate(users, model, rate, "P3b")]
        self.assertTrue(all(math.isfinite(entry[0]) for arm in arms for entry in arm))

    def test_overlapping_decision_predicates(self):
        rows = [dict(k=8, gbps=b, model="Qwen3-14B", clear_share=0, clear_worst=1,
                     near_share=1, p0_all=1, p0_majority=1, best="P3", best_true="P3_true")
                for b in CONFIG["sourced_gbps"]]
        result = decision(rows)
        self.assertEqual(result["verdict"], "PREMISE STANDS / PREMISE NARROW / PREMISE FAILS")


if __name__ == "__main__":
    unittest.main()

import json
import unittest

from audit import arrival_table, cohorts, robust_bound
from run import P1, coordinates, envelope, fits
from score import count_cases, group_result


class AuditTests(unittest.TestCase):
    def test_original_p1_witness(self):
        rows = {}
        with (P1 / "raw.jsonl").open(encoding="utf-8") as raw:
            for line in raw:
                row = json.loads(line)
                if row["id"] in (38, 518):
                    rows[row["id"]] = row
        rows = [{"id": i, **fits(row)} for i, row in sorted(rows.items())]
        self.assertEqual([r["actual_misses"] for r in rows], [1, 1])
        self.assertEqual([r["eligible"] for r in rows], [22, 22])
        self.assertEqual([(r["splits"]["edge"]["bound"], r["splits"]["ran"]["bound"]) for r in rows],
                         [(1, 3), (4, 1)])
        self.assertTrue(group_result(rows)["reversal"])
        self.assertEqual(count_cases(rows)["gap"], 1)

    def test_predeclared_inputs_only(self):
        designs = list(coordinates())
        self.assertEqual(len(designs), 4032)
        self.assertEqual(len({r["group"] for r in designs}), 576)
        self.assertEqual(len({tuple(r["floor"]) for r in designs}), 12)
        self.assertTrue(all(sum(r["arrivals"]) == 23 for r in designs))
        with (P1 / "raw.jsonl").open(encoding="utf-8") as raw:
            old = {tuple(json.loads(line)["floor"]) for line in raw}
        self.assertTrue(old.isdisjoint({tuple(r["floor"]) for r in designs}))

    def test_late_packets_remain_in_fifo(self):
        self.assertEqual(cohorts([2, 1], [0, 2, 1], 0, 1), 3)
        self.assertEqual(cohorts([2, 1], [0, 2, 1], 0, 2), 0)

    def test_interval_minimization_and_clock(self):
        peaks = (2, 1, 3, 5, 1, 4, 3, 2, 4, 5)
        self.assertEqual(arrival_table(peaks), envelope(peaks))
        table = arrival_table((3, 3))
        self.assertEqual(robust_bound(table, (0, 3, 0), 1, 0, 1), 6)

    def test_single_opposite_bound_preferences_not_a_reversal(self):
        template = {"safe": True}
        row_a = {**template, "splits": {"edge": {"approve": True, "bound": 0},
                                          "ran": {"approve": True, "bound": 1}}}
        row_b = {**template, "splits": {"edge": {"approve": True, "bound": 1},
                                          "ran": {"approve": True, "bound": 0}}}
        result = group_result([row_a, row_b])
        self.assertTrue(result["eligible"] and result["rank_reversal"])
        self.assertFalse(result["reversal"])


if __name__ == "__main__":
    unittest.main()

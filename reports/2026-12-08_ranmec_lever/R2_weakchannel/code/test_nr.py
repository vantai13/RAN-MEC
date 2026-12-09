"""Compare against the independently MATLAB-generated srsRAN fixtures."""
import re
import unittest
from pathlib import Path

from nr import N_PRB, MCS, grant_table, snr_to_mcs, tbs_bits

REFERENCE = (Path(__file__).resolve().parents[1] /
             "sources/srsRAN_Project/tests/unittests/ran/sch/tbs_calculator_test_data.h")
VECTOR = re.compile(
    r"\{\{(\d+), (\d+), (\d+), \{modulation_scheme::(\w+), ([\d.]+)\}, "
    r"(\d+), (\d+), (\d+)\}, (\d+)\}"
)


class TestNR(unittest.TestCase):
    def test_matlab_reference(self):
        mods = {"PI_2_BPSK": 1, "BPSK": 1, "QPSK": 2, "QAM16": 4,
                "QAM64": 6, "QAM256": 8}
        vectors = VECTOR.findall(REFERENCE.read_text())
        self.assertGreaterEqual(len(vectors), 5)
        for symbols, dmrs, overhead, mod, rate, layers, scaling, prbs, answer in vectors:
            actual = tbs_bits(int(prbs), mods[mod], float(rate), int(layers),
                              int(symbols), int(dmrs), int(overhead), int(scaling))
            self.assertEqual(actual, int(answer), (symbols, dmrs, overhead, mod, rate,
                                                 layers, scaling, prbs))
        print(f"MATLAB reference vectors: {len(vectors)}")

    def test_grant_domain(self):
        for rank in (1, 2):
            table = grant_table(rank)
            self.assertEqual(len(table), len(MCS))
            for row in table:
                self.assertEqual(len(row), N_PRB + 1)
                self.assertEqual(row[0], 0)
                self.assertEqual(sorted(row), list(row))

    def test_snr_threshold(self):
        self.assertEqual(snr_to_mcs(-100), 0)
        self.assertEqual(snr_to_mcs(2.5425), 7)
        self.assertEqual(snr_to_mcs(100), 28)


if __name__ == "__main__":
    unittest.main(verbosity=2)

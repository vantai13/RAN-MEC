import re

from p3m import nr
from p3m.config import WORKSPACE
from p3m.radio import Radio, lte_tbs


def v1():
    reference = (WORKSPACE.parent / "2026-12-08_ranmec_lever/R2_weakchannel"
                 "/sources/srsRAN_Project/tests/unittests/ran/sch/tbs_calculator_test_data.h")
    vector = re.compile(r"\{\{(\d+), (\d+), (\d+), \{modulation_scheme::(\w+), ([\d.]+)\}, "
                        r"(\d+), (\d+), (\d+)\}, (\d+)\}")
    mods = {"PI_2_BPSK": 1, "BPSK": 1, "QPSK": 2, "QAM16": 4, "QAM64": 6, "QAM256": 8}
    vectors = vector.findall(reference.read_text())
    assert len(vectors) >= 5
    for symbols, dmrs, overhead, mod, rate, layers, scaling, prbs, answer in vectors:
        assert nr.tbs_bits(int(prbs), mods[mod], float(rate), int(layers), int(symbols),
                           int(dmrs), int(overhead), int(scaling)) == int(answer)
    return {"lte_24": lte_tbs(26, 24), "lte_26": lte_tbs(26, 26), "nr_fixture_n": len(vectors)}


def test_v1_tbs():
    result = v1()
    assert (result["lte_24"], result["lte_26"]) == (2196, 2385)
    for rank in (1, 2):
        table = nr.grant_table(rank)
        assert len(table) == len(nr.MCS)
        for row in table:
            assert len(row) == nr.N_PRB + 1 and row[0] == 0 and sorted(row) == list(row)
    assert [nr.snr_to_mcs(x) for x in (-100, 2.5425, 100)] == [0, 7, 28]
    lte = Radio("LTE", 50)
    assert lte.groups() == (3,) * 16 + (2,)
    assert sum(lte.groups(False)) == 48
    radio = Radio("NR", 51, (14, 8, 0), bwp_start=2, control_symbols=2)
    assert radio.groups() == (2,) + (4,) * 12 + (1,)
    assert radio.capacities(28, radio.symbols(0))[-1] > radio.capacities(28, radio.symbols(1))[-1] > 0
    assert radio.capacities(28, radio.symbols(2))[-1] == 0

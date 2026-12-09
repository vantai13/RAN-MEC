"""Verify M2 parameter transcription and E3 configuration arithmetic.

Doan Van Tai · Codex · 2026-12-08 · briefs/M2_params.md.
"""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from math import ceil, isclose, log1p
from pathlib import Path
import re
import sys
from urllib.parse import urlparse

import yaml


class UniqueKeyLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(key, deep=deep) for key, _ in node.value]
        if len(keys) != len(set(keys)):
            raise ValueError(f"Duplicate YAML key at {node.start_mark}")
        return super().construct_mapping(node, deep=deep)


HERE = Path(__file__).resolve().parent
DOWNLOADS = Path("/home/vantai/papers/r2/p3math/M2")
R2_NR = (
    HERE.parent.parent
    / "2026-12-08_ranmec_lever/R2_weakchannel/code/nr.py"
)


def verify_metadata(params):
    flags = Counter()
    for section, parameters in params.items():
        if section == "schema_version":
            continue
        for name, entry in parameters.items():
            assert {"value", "unit", "source", "reading_level", "assumption"} <= entry.keys(), name
            assert entry["unit"] and entry["source"]["locator"], name
            assert urlparse(entry["source"]["url"]).scheme == "https", name
            assert entry["reading_level"] in ("abstract", "targeted", "full"), name
            assert isinstance(entry["assumption"], bool), name
            if entry["assumption"]:
                assert entry["range"], name
            flags[entry["assumption"]] += 1
    print(f"PASS YAML {sum(flags.values())} entries, {flags[False]} sourced, {flags[True]} assumptions")


def value_group(params, section):
    return {name: entry["value"] for name, entry in params[section].items()}


def verify_radio_tables(cell, channel):
    text101 = (DOWNLOADS / "nr101.txt").read_text()
    bw_table = text101.split("Table 5.3.2-1: Maximum transmission bandwidth configuration NRB", 1)[1]
    fr1 = next(row.split() for row in bw_table.splitlines() if row.strip().startswith("30 "))
    assert list(cell["prbs_by_bandwidth_mhz"].values()) == [int(n) for n in fr1[2:]]
    text214 = (DOWNLOADS / "nr214.txt").read_text()
    rbg_table = text214.split("Table 5.1.2.2.1-1: Nominal RBG size P", 1)[1]
    rows = re.findall(r"^\s+(\d+)\s+–\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$", rbg_table, re.M)[:4]
    assert len(rows) == len(cell["rbg_nominal_prbs"]) == 4
    for text_row, yaml_row in zip(rows, cell["rbg_nominal_prbs"], strict=True):
        assert list(map(int, text_row)) == [
            *yaml_row["bwp_prbs"], yaml_row["config1"], yaml_row["config2"], yaml_row["config3"]
        ]
    for number, count in ((1, 29), (2, 28)):
        table = text214.split(f"Table 5.1.3.1-{number}: MCS index table {number} for PDSCH", 1)[1]
        rows = re.findall(r"^\s+(\d+)\s+(\d+)\s+(\d+(?:\.\d+)?)\s+([\d.]+)\s*$", table, re.M)[:count]
        assert [int(row[0]) for row in rows] == list(range(count))
        assert [[int(row[1]), float(row[2])] for row in rows] == cell[f"pdsch_mcs_table{number}"]
    text_awgn = (DOWNLOADS / "awgn.txt").read_text()
    table = text_awgn.split("Table 5. The values of SNR Threshold", 1)[1].split("Figure 6.", 1)[0]
    snr_lines = [line.replace("−", "-") for line in table.splitlines() if "SNR Threshold [dB]" in line]
    observed = [float(m) for line in snr_lines for m in re.findall(r"-?\d+\.\d+", line)]
    assert len(observed) == 15 and observed == sorted(observed) == channel["awgn_cqi1_thresholds"]
    srs = (DOWNLOADS / "srs_mcs_calculator.cpp").read_text()
    rows = re.findall(r"^\s*\{(-1, [\d, ]+)\},$", srs, re.M)[:2]
    for number, row in enumerate(rows, start=1):
        assert [None, *map(int, row.split(", ")[1:])] == channel["dl_cqi_to_mcs"][f"table{number}"]
    assert len(rows) == 2
    print("PASS source-table comparison 15 PRB entries, 4 RBG rows, 57 MCS rows, 15 CQI thresholds, 2 CQI maps")



def verify_traffic_and_cutover_sources(params, xr):
    tr838 = (DOWNLOADS / "xr838.txt").read_text()
    table_vr = tr838.split("Table 5.3.1-1: Statistical parameters for single stream DL VR traffic model", 1)[1]
    table_cg = tr838.split("Table 5.4.1-1: Statistical parameters for single stream CG traffic model", 1)[1]
    for name, table in (("vr_ar", table_vr), ("cg", table_cg)):
        rates = re.search(r"data rate: R +\| Mbps +\| ([\d, ]+)\|", table).group(1)
        assert sorted(int(rate) for rate in rates.split(",")) == sorted(xr[f"{name}_bitrate_mbps"])
        fps = re.search(r"frame generation rate: F +\| fps or Hz +\| (\d+)", table)
        assert int(fps.group(1)) == xr["frame_rate_fps"]
        pdb = re.search(r"PDB +\| ms +\| (\d+)", table)
        assert int(pdb.group(1)) == xr[f"{name}_pdb_ms"]
    assert "STD | byte | 10.5% of M" in tr838
    assert "Truncation range | ms | [-4, 4] | [-5, 5]" in tr838
    assert "STD | ms | 2" in tr838
    tr812 = (DOWNLOADS / "nr812.txt").read_text()
    assert "FTP Model 3 with Poisson arrival" in tr812
    tr864 = (DOWNLOADS / "nr864.txt").read_text()
    assert "FTP3 (0.5MB as packet size, 200ms as mean inter-arrival time), FTP3 IM" in tr864
    assert "(0.1MB as packet size, 2s as mean inter-arrival time)" in tr864

    warp = (DOWNLOADS / "edgewarp.txt").read_text()
    metrics = value_group(params, "cutover")["measured_edgewarp_blocking_ms"]
    for prefix, rows in (("carmap", 4), ("emp", 5)):
        table_text = warp.split(f"Table {rows}: ", 1)[0]
        observed = re.findall(r"^[ ]+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)$", table_text, re.M)[-3:]
        assert len(observed) == 3
        assert [float(row[2]) for row in observed] == metrics[f"{prefix}_baseline"]
        assert [float(row[3]) for row in observed] == metrics[f"{prefix}_presync"]
    print("PASS XR profiles, truncated-normal settings, FTP3 Poisson evidence and 6 EdgeWarp table rows")


def verify_regimes(params, cell, xr):
    spec = spec_from_file_location("r2_nr_for_check", R2_NR)
    radio = module_from_spec(spec)
    spec.loader.exec_module(radio)
    configs = value_group(params, "regimes")
    defaults = configs.pop("common")
    for name, config in configs.items():
        n_prb = cell["prbs_by_bandwidth_mhz"][config["bandwidth_mhz"]]
        assert n_prb == config["prbs"]
        rbg_row = next(
            row for row in cell["rbg_nominal_prbs"]
            if row["bwp_prbs"][0] <= n_prb <= row["bwp_prbs"][1]
        )
        p = rbg_row[f"config{defaults['rbg_configuration']}"]
        group_count = ceil(n_prb / p)
        tail = n_prb - (group_count - 1) * p
        assert 1 <= tail <= p
        tdd = cell[config["tdd"]]
        symbols = tdd["dl_symbols"]
        assert len(symbols) == len(tdd["pattern"]) == tdd["period_ms"] / cell["slot_ms"]
        assert all((kind == "U") == (sym == 0) for kind, sym in zip(tdd["pattern"], symbols, strict=True))
        assert all(sym == 14 for kind, sym in zip(tdd["pattern"], symbols, strict=True) if kind == "D")
        usable_symbols = [max(0, sym - defaults["control_symbols"]) for sym in symbols]
        dmrs = defaults["dmrs_re_per_prb"]
        overhead = defaults["xoverhead_re_per_prb"]
        assert all(12 * sym > dmrs + overhead for sym in usable_symbols if sym)
        total_bytes = sum(
            radio.tbs_bits(n_prb, *cell["pdsch_mcs_table1"][-1], symbols=sym, dmrs=dmrs, overhead=overhead) // 8
            for sym in usable_symbols if sym
        )
        peak_mbps = 8 * total_bytes / (tdd["period_ms"] * 1000)
        for stream in (config["protected"], config["rival"]):
            assert stream["fps"] == xr["frame_rate_fps"]
            kind = "cg" if stream["profile"] == "CG" else "vr_ar"
            assert stream["bitrate_mbps"] in xr[f"{kind}_bitrate_mbps"]
            assert stream["release_deadline_ms"] == xr[f"{kind}_pdb_ms"]
        assert len(config["ue_distances_m"]["competitor_pool"]) == 4
        print(
            f"PASS {name}: PRB={n_prb}, RBG={group_count}x(P={p}, last={tail}), "
            f"slot_mask={usable_symbols}, MCS28 solo ceiling={peak_mbps:.3f} Mb/s"
        )


def main():
    with (HERE / "params.yaml").open() as stream:
        params = yaml.load(stream, Loader=UniqueKeyLoader)
    verify_metadata(params)
    cell = value_group(params, "nr_cell")
    xr = value_group(params, "xr")
    verify_radio_tables(cell, value_group(params, "channel"))
    verify_traffic_and_cutover_sources(params, xr)
    for bitrate, stats in xr["frame_size_examples"].items():
        mean = bitrate * 1e6 / (8 * xr["frame_rate_fps"])
        assert isclose(mean, stats["mean"]) and isclose(mean * xr["frame_std_ratio"], stats["sd"])
    assert isclose(xr["target_per"], 1 - 0.99)
    scheduler = value_group(params, "scheduler")
    assert isclose(scheduler["srsran_dl_ewma_efold_ms"], -cell["slot_ms"] / log1p(-scheduler["srsran_dl_ewma_alpha"]))
    assert isclose(scheduler["oai_dl_ewma_efold_updates"], -1 / log1p(-scheduler["oai_dl_ewma_alpha"]))
    cutover = value_group(params, "cutover")
    assert cutover["g1_delta_a_ms"] > cutover["g1_delta_b_ms"] >= 0
    assert cutover["g4_mu_a_fps"] > xr["frame_rate_fps"]
    print("PASS frame-size moments, PER, both EWMA constants and G1/G4 nominal inequalities")
    verify_regimes(params, cell, xr)
    print(f"Python {sys.version.split()[0]}, PyYAML {yaml.__version__}")


if __name__ == "__main__":
    main()

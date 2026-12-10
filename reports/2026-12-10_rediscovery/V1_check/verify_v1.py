"""Recheck the local evidence for V1 with Python 3 in isolated mode."""

import csv
import hashlib
import json
import re
import sqlite3
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PAPERS = Path.home() / "papers/r2"
BASE = PAPERS / "rediscovery/datasets"

PDF_VERIFICATION = (
    ("SMEC", "rediscovery/smec/evidence/SMEC_NSDI26.pdf", 3,
     ("7%, 20% and 47%", "measured at 2am")),
    ("SMEC", "rediscovery/smec/evidence/SMEC_NSDI26.pdf", 18,
     ("only about 5 %", "over 98 %")),
    ("QCON", "sysrules/_src/P2_QCON_NSDI26.pdf", 5,
     ("16.3 Mbps and drops to 1 FPS at the P01", "0.1∼0.4 Mbps")),
    ("Domino", "rediscovery/survey/Domino/Domino.pdf", 2,
     ("cross-traffic (28%), retransmissions (42%), and poor-quality channels (12%)",)),
    ("Domino", "rediscovery/survey/Domino/Domino.pdf", 9,
     ("approximately 5 ms to 25 ms",)),
    ("Domino", "rediscovery/survey/Domino/Domino.pdf", 10,
     ("subsequent four HARQ retransmissions", "105 ms after the initial failed transmis",
      "approximately 300 ms")),
    ("Domino", "rediscovery/survey/Domino/Domino.pdf", 11,
     ("up to 3-4 times per minute", "≈2.8 s", "30 fps", "4.6 s")),
    ("ARMA", "rediscovery/survey/arma/arma.pdf", 3,
     ("26% and 8%, respectively", "Wavelength Zone")),
    ("Teleop5G", "rediscovery/survey/Teleop5G/Teleop5G.pdf", 6,
     ("raw MJPEG camera", "29.2% of frames")),
    ("Teleop5G", "rediscovery/survey/Teleop5G/Teleop5G.pdf", 7,
     ("0.487%", "17%", "45 ms")),
    ("Shin", "rediscovery/survey/vlm/vlm.pdf", 3,
     ("62 of 105", "adding about 330ms", "PE and 300ms for VLM-S")),
)


def csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def check_pdfs():
    for name, location, page, evidence in PDF_VERIFICATION:
        path = PAPERS / location
        raw = subprocess.check_output(
            ["pdftotext", "-f", str(page), "-l", str(page), "-raw", str(path), "-"],
            text=True,
        )
        joined = " ".join(raw.split())
        assert all(item in joined for item in evidence), (name, page, evidence)
        print(f"PASS PDF {name} trang {page}")
    shin = PAPERS / "rediscovery/survey/vlm/vlm.pdf"
    assert hashlib.sha256(shin.read_bytes()).hexdigest() == (
        "5ddc61818106fef56730fc42c9c2acd75edc24309864710efc8dba0f443b7d19"
    )


def check_samples():
    cell = BASE / "CellReplay/cellular-traces.zip"
    with ZipFile(cell) as archive:
        files = [
            item for item in archive.infolist()
            if not item.is_dir() and not item.filename.startswith("__MACOSX/")
        ]
        sample = "tmobile/stationary-good/down-delay-light-pdo"
        with archive.open(sample) as trace:
            timestamps = [int(trace.readline().split()[0]) for _ in range(4)]
        assert timestamps == [0, 50, 101, 151]
        assert archive.testzip() is None
    assert len(files) == 36
    cell_stats = {
        "files": len(files),
        "uncompressed_bytes": sum(row.file_size for row in files),
        "trace_directories": len({Path(row.filename).parent for row in files}),
        "first_sample_time_ms": timestamps,
    }

    domino = BASE / "Domino"
    with ZipFile(domino / "exp.zip") as archive:
        names = archive.namelist()
        assert len(names) == 11 and all(name.endswith(".pdf") for name in names)
        assert archive.testzip() is None
    with (domino / "122223-dci-dl.tsv").open(newline="") as handle:
        widths = Counter(len(row) for row in csv.reader(handle, delimiter="\t"))
    assert widths == {15: 913378}
    domino_stats = {"tsv_rows": sum(widths.values()), "tsv_widths": dict(widths),
                    "figure_pdfs_in_zip": len(names)}

    pilot = BASE / "IMC22_Remote_Piloting"
    fields, rows = csv_rows(pilot / "handovers-fig4a+10b.csv")
    assert {"start_ts", "end_ts", "target_phys_cell", "pi", "provider"} <= set(fields)
    handovers = sum(
        bool(row["start_ts"] and row["end_ts"]) and
        datetime.fromisoformat(row["end_ts"]) >= datetime.fromisoformat(row["start_ts"])
        for row in rows
    )
    assert len(rows) == handovers == 2457
    with sqlite3.connect(
        pilot.joinpath("test.sqlite3").as_uri() + "?mode=ro&immutable=1", uri=True
    ) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        assert db.execute("PRAGMA quick_check").fetchone() == ("ok",)
        assert db.execute("SELECT count(*) FROM scream").fetchone() == (2131,)
        tables = [row[0] for row in db.execute(
            "SELECT name FROM sqlite_schema WHERE type='table' ORDER BY name"
        )]
        assert tables == ["index", "scream", "sqlite_sequence"]
    pilot_stats = {"handover_rows_with_two_timestamps": handovers,
                   "fixture_user_tables": ["index", "scream"], "fixture_scream_rows": 2131}

    uplink = BASE / "RealTime_Uplink_4G5G/webrtc_aggregated.csv"
    fields, rows = csv_rows(uplink)
    keys = ("Average VMAF", "PCC Cell PCI", "PCC UL MCS",
            "PCC PDCCH UL Grant Count", "PCC TB0 UL HARQ NACK Total ReTx")
    nonempty = {key: sum(bool(row[key]) for row in rows) for key in keys}
    sessions = Counter(row["Folder Name"] for row in rows)
    assert len(fields) == 2774 and len(rows) == 2444 and len(sessions) == 40
    assert all(value > 0 for value in nonempty.values())
    uplink_stats = {
        "rows": len(rows), "columns": len(fields), "recordings": len(sessions),
        "seconds_min": min(sessions.values()), "seconds_max": max(sessions.values()),
        "nonempty_values": nonempty,
    }
    return {"CellReplay": cell_stats, "Domino": domino_stats,
            "IMC22_Remote_Piloting": pilot_stats, "RealTime_Uplink_4G5G": uplink_stats}


def check_wheels():
    base = BASE / "Wheels_IMC23"
    report = []
    for index in range(5):
        app_fields, app_rows = csv_rows(base / f"app-{index:03d}.csv")
        _, radio_rows = csv_rows(base / f"xcal-{index:03d}.csv")
        assert {"avail", "offload", "recv"} <= set(app_fields)
        app_ranges = [(int(row["avail"]), int(row["recv"])) for row in app_rows]
        assert all(start <= end for start, end in app_ranges)
        event_candidates = []
        start = None
        for row in radio_rows:
            event = row["Event 5G-NR/LTE Events"]
            if event not in {"Handover Attempt", "Handover Success"}:
                continue
            when = datetime.fromisoformat(row["TIME_STAMP"]).replace(tzinfo=timezone.utc)
            if event == "Handover Attempt":
                start = when
            elif start is not None and when >= start:
                start_ms = start.timestamp() * 1000
                end_ms = when.timestamp() * 1000
                event_candidates.append({
                    "duration_ms": round((when - start).total_seconds() * 1000, 3),
                    "frames_completed_before_attempt": sum(
                        recv < start_ms for _, recv in app_ranges
                    ),
                    "frames_captured_after_success": sum(
                        avail > end_ms for avail, _ in app_ranges
                    ),
                })
                start = None
        report.append({
            "run": f"{index:03d}", "app_frames": len(app_rows), "xcal_rows": len(radio_rows),
            "pairs": event_candidates,
        })
    assert report[0]["pairs"][0]["duration_ms"] == 52.794
    required = {"TIME_STAMP", "FPS", "Number of frames dropped", "Frame drop percentage"}
    fields, rows = csv_rows(base / "2022_08_08_09_33_54_framedrop.csv")
    assert required <= set(fields) and len(rows) == 192
    return report


def check_outputs():
    for name in ("REPORT.md", "CHECK_NUMBERS.md", "DATASETS.md", "SEARCH_LOG.md", "SOURCES.csv"):
        assert (HERE / name).stat().st_size > 0
    headings = re.findall(
        r"^## (\d+)\. .* \((KHỚP MỘT PHẦN|KHỚP|SAI)\)$",
        (HERE / "CHECK_NUMBERS.md").read_text(),
        re.MULTILINE,
    )
    assert [int(index) for index, _ in headings] == list(range(1, 11))
    verdicts = Counter(verdict for _, verdict in headings)
    assert verdicts == {"KHỚP": 7, "KHỚP MỘT PHẦN": 3}
    fields, sources = csv_rows(HERE / "SOURCES.csv")
    assert fields == ["id", "tên bài", "năm", "venue", "DOI hoặc arXiv",
                      "trạng thái", "đường dẫn PDF cục bộ hoặc tình trạng OA", "mức đọc"]
    assert len({row["id"] for row in sources}) == len(sources)
    for row in sources:
        path = row["đường dẫn PDF cục bộ hoặc tình trạng OA"]
        if path.startswith("/"):
            assert Path(path).is_file(), path
    print("PASS 10 nhãn và đường dẫn trong SOURCES.csv")


def check_manifest():
    manifest = json.loads((HERE / "DATASET_MANIFEST.json").read_text())
    entries = manifest["samples"]
    assert len({row["path_relative_to_datasets"] for row in entries}) == len(entries)
    assert sum(row["bytes"] for row in entries) == manifest["sample_bytes_total"]
    for row in entries:
        path = BASE / row["path_relative_to_datasets"]
        assert path.stat().st_size == row["bytes"], path
        with path.open("rb") as handle:
            assert hashlib.file_digest(handle, "sha256").hexdigest() == row["sha256"], path
    print(f"PASS SHA-256 và kích thước của {len(entries)} file mẫu")


def main():
    check_pdfs()
    stats = check_samples()
    stats["Wheels_IMC23_ar_h264_tmobile"] = check_wheels()
    check_outputs()
    check_manifest()
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    print("PASS kiểm mẫu và ghép mốc thời gian")


if __name__ == "__main__":
    main()

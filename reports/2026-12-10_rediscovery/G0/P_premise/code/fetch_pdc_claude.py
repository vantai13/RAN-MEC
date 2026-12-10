"""Claude copy (10/12/2026, Codex out of quota): traces mode extended to rtp stats, notes and dcilog."""
"""Selective download using Princeton's public catalog and HTTP byte ranges."""
import argparse
import concurrent.futures
import json
from pathlib import Path, PurePosixPath
import re
import stat
import struct
import urllib.request
import zipfile

ROOT = Path.home() / "papers/r2/rediscovery/datasets/G0P_Domino_PDC"
LIMIT = 9_800_000_000
USER_AGENT = "research-data-client/1.0"

def request_range(record, start, end, out, attempts=4):
    expected = end - start + 1
    if out.exists() and out.stat().st_size == expected:
        return
    if not 0 <= start <= end < record["size"] or expected > LIMIT:
        raise ValueError((start, end))
    request = urllib.request.Request(record["download_url"], headers={
        "User-Agent": USER_AGENT, "Range": f"bytes={start}-{end}",
    })
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                content_range = response.headers.get("Content-Range")
                if response.status != 206 or content_range not in (
                    f"bytes {start}-{end}/*", f"bytes {start}-{end}/{record['size']}"
                ):
                    raise ValueError((response.status, content_range))
                remaining = expected
                with out.open("wb") as stream:
                    while remaining:
                        data = response.read(min(1 << 20, remaining))
                        if not data:
                            raise EOFError(out.name)
                        stream.write(data)
                        remaining -= len(data)
            return
        except (OSError, EOFError):
            if attempt + 1 == attempts:
                raise

def index(record, cell):
    size = record["size"]
    tail_size = min(65536, size)
    tail_path = ROOT / f"{cell}.tail"
    request_range(record, size-tail_size, size-1, tail_path)
    tail = tail_path.read_bytes()
    eocd = tail.rindex(b"PK\x05\x06")
    locator = eocd - 20
    if tail[locator:locator+4] == b"PK\x06\x07":
        end_offset = struct.unpack_from("<Q", tail, locator+8)[0]
        offset = end_offset - (size-tail_size)
        if tail[offset:offset+4] != b"PK\x06\x06":
            raise ValueError("Unexpected ZIP64 EOCD")
        cd_size, cd_offset = struct.unpack_from("<QQ", tail, offset+40)
    else:
        cd_size, cd_offset = struct.unpack_from("<II", tail, eocd+12)
    directory = ROOT / f"{cell}.directory"
    request_range(record, cd_offset, cd_offset+cd_size-1, directory)
    archive_path = ROOT / f"{cell}.sparse.zip"
    with archive_path.open("wb") as output:
        output.seek(cd_offset)
        output.write(directory.read_bytes())
        output.seek(size-tail_size)
        output.write(tail)
    return archive_path

def intervals(entries, ordered, archive_offset):
    offsets = [item.header_offset for item in ordered] + [archive_offset]
    ends = dict(zip(offsets, offsets[1:]))
    ranges = []
    for item in sorted(entries, key=lambda entry: entry.header_offset):
        start, end = item.header_offset, ends[item.header_offset]
        if ranges and start - ranges[-1][1] <= 32768 and end - ranges[-1][0] <= 32_000_000:
            ranges[-1] = (ranges[-1][0], end)
        else:
            ranges.append((start, end))
    return ranges

def inventory(cell):
    with zipfile.ZipFile(ROOT / f"{cell}.sparse.zip") as archive:
        return [item for item in archive.infolist() if not item.is_dir()]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["index", "fig21", "traces"])
    args = parser.parse_args()
    records = {
        record["full_path"].split("/")[1]: record
        for record in json.loads((ROOT / "catalog.json").read_text())["files"]
        if record["full_path"].startswith("data_webrtc/")
        and "/Wired_Network/" not in record["full_path"]
    }
    if args.mode == "index":
        with concurrent.futures.ThreadPoolExecutor(4) as pool:
            list(pool.map(lambda pair: index(pair[1], pair[0]), records.items()))
        for cell in records:
            entries = inventory(cell)
            manifest = [dict(path=i.filename, size=i.file_size, compressed=i.compress_size)
                        for i in entries]
            (ROOT / f"{cell}.manifest.json").write_text(json.dumps(manifest, indent=2))
            print(cell, len(entries), sum(i.compress_size for i in entries), flush=True)
        return

    plans = {}
    for cell in records:
        if args.mode == "fig21" and cell != "T-Mobile_15MHz":
            continue
        with zipfile.ZipFile(ROOT / f"{cell}.sparse.zip") as archive:
            ordered = sorted(archive.infolist(), key=lambda i: i.header_offset)
            entries = []
            for item in ordered:
                name = PurePosixPath(item.filename).name
                if args.mode == "fig21":
                    use = "/data_exp0418/" in "/" + item.filename and name in {
                        "1745261055-in-rtp-2.csv", "webrtc-0418-join-pkts-down.csv",
                        "1745261055-out-rtp-1.csv", "DL_tbs_delay_0418.mat",
                    }
                else:
                    use = bool(re.search(r"(-join-pkts-(up|down)|-gcc-[12]|-in-rtp-[12]|-out-rtp-[12])\.csv$|^rnti\.txt$|^notes\.txt$|^dcilog\.csv$", name, re.I))
                    use = use and item.compress_size < 120_000_000
                if use and not item.is_dir() and not item.filename.startswith("__MACOSX/"):
                    entries.append(item)
            plans[cell] = entries, intervals(entries, ordered, archive.start_dir)
    budget = sum(end-start for _, ranges in plans.values() for start, end in ranges)
    print(f"{args.mode} budget bytes {budget}", flush=True)
    if budget > LIMIT // 2:  # includes one full retry per range
        raise ValueError("Transfer exceeds budget including retries")
    for cell, (entries, ranges) in plans.items():
        dest = ROOT / cell
        dest.mkdir(exist_ok=True)
        chunks = dest / "ranges"
        chunks.mkdir(exist_ok=True)
        def download(pair):
            start, end = pair
            out = chunks / f"{start}-{end}.bin"
            request_range(records[cell], start, end-1, out)
            return start, out
        print(f"{cell} members={len(entries)} requests={len(ranges)} bytes={sum(b-a for a,b in ranges)}", flush=True)
        path = ROOT / f"{cell}.sparse.zip"
        with concurrent.futures.ThreadPoolExecutor(4) as pool, path.open("r+b") as sparse:
            for future in concurrent.futures.as_completed([pool.submit(download, interval) for interval in ranges]):
                start, out = future.result()
                sparse.seek(start)
                with out.open("rb") as stream:
                    while data := stream.read(1 << 20):
                        sparse.write(data)
        with zipfile.ZipFile(path) as archive:
            for item in entries:
                relative = PurePosixPath(item.filename)
                if relative.is_absolute() or ".." in relative.parts or stat.S_ISLNK(item.external_attr >> 16):
                    raise ValueError("Unsafe archive member")
                target = dest.joinpath(*relative.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(item) as data, target.open("wb") as output:
                    while block := data.read(1 << 20):
                        output.write(block)
        print(f"{cell} CRC OK {len(entries)} members", flush=True)

if __name__ == "__main__":
    main()

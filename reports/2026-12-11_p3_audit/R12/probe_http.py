import argparse
import csv
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def fetch(row, destination):
    name, url, byte_range, maximum = row
    body = destination / name
    command = ["curl", "-q", "-sSL", "--connect-timeout", "7", "--max-time", "32",
               "--max-filesize", maximum, "--output", str(body),
               "--write-out", "%{http_code}\t%{size_download}\t%{time_total}\t"
               "%{content_type}\t%{url_effective}"]
    if byte_range:
        command.extend(["--range", byte_range])
    command.append(url)
    result = subprocess.run(command, capture_output=True, text=True)
    status, size, seconds, mime, redirect = result.stdout.split("\t", 4)
    return (name, url, byte_range, maximum, status, result.returncode, size, seconds,
            mime, redirect, result.stderr.strip())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("targets", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    args.destination.mkdir(parents=True, exist_ok=True)
    with args.targets.open(newline="") as stream:
        targets = list(csv.reader(stream, delimiter="\t"))[1:]
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(lambda row: fetch(row, args.destination), targets))
    with args.log.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("item", "url", "range", "max_bytes", "http", "curl_exit",
                         "bytes", "wall_s", "content_type", "effective_url", "error"))
        writer.writerows(rows)
    print(f"{len(rows)} GETs; {sum(int(row[6]) for row in rows)} downloaded body bytes")


if __name__ == "__main__":
    main()

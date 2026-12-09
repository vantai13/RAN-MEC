"""Print a standalone SVG as a one-page vector PDF."""
import argparse
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("destination", type=Path)
parser.add_argument("--chromium", required=True, type=Path)
args = parser.parse_args()

svg = args.source.read_text(encoding="utf-8")
root = ElementTree.fromstring(svg)
_, _, width, height = (float(value) for value in root.attrib["viewBox"].replace(",", " ").split())
width_pt = 508
height_pt = width_pt * height / width
for element in root.iter():
    tag = element.tag.rsplit("}", 1)[-1]
    if tag in {"image", "script", "foreignObject"}:
        raise ValueError(f"Expected a standalone vector, got {tag}")
    for key, value in element.attrib.items():
        if key.rsplit("}", 1)[-1] == "href" and not value.startswith("#"):
            raise ValueError(f"Expected a local SVG reference, got {value}")

with TemporaryDirectory(prefix="rank-mec-figure-") as temporary:
    work = Path(temporary)
    html = work / "figure.html"
    html.write_text(
        f"""<!doctype html><meta charset="UTF-8"><style>
        @page {{ size: {width_pt}pt {height_pt:.6f}pt; margin: 0; }}
        html, body {{ margin: 0; padding: 0; -webkit-print-color-adjust: exact; }}
        svg {{ display: block; width: {width_pt}pt; height: {height_pt:.6f}pt; }}
        </style>{svg[svg.index('<svg') :]}""",
        encoding="utf-8",
    )
    command = [
        str(args.chromium.resolve()), "--disable-gpu", "--no-pdf-header-footer",
        f"--user-data-dir={work / 'profile'}",
        f"--print-to-pdf={args.destination.resolve()}", html.as_uri(),
    ]
    if os.geteuid() == 0 or "WSL_DISTRO_NAME" in os.environ:
        command.insert(1, "--no-sandbox")
    subprocess.run(command, check=True)

"""Assemble a portable local research artifact without changing archived sources."""
import argparse
import hashlib
import os
import shutil
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("output",type=Path)
args=parser.parse_args()
root=args.output.resolve()
root.mkdir()
paper=Path(__file__).resolve().parents[1]
author_root=paper.parents[1]
old=paper.parent
reports=author_root/"brainstorm_idea/r2/reports"
prefix="2026-12-07_huong3_"
phases=("feasibility","long_paper","p1","p4","p5","ran_validation","p6","p7","p7_generalization")
archive_paths={}


def copy(source,dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(source,dest)
    archive_paths[source.resolve()]=dest


def file_ok(path):
    if any(part in ("__pycache__","build",".git") for part in path.parts):
        return False
    return bool(path.suffix) and path.suffix not in (".pyc",".o",".so")


for phase in phases:
    source=reports/(prefix+phase)
    for path in sorted(source.rglob("*")):
        if path.is_file() and file_ok(path.relative_to(source)):
            copy(path,root/"reports"/source.name/path.relative_to(source))
for rel in ("main.tex","Definition.tex","ref.bib","IEEEabrv.bib","IEEEtran.cls","IEEEtran.bst",
            "README.md","RAN_MEC_Long_Paper_v05.pdf","ledger/check_evidence.py","ledger/CLAIMS.md"):
    copy(paper/rel,root/"paper"/rel)
for folder in ("sections","figures"):
    for path in (paper/folder).glob("*"):
        if path.is_file() and path.suffix in (".tex",".pdf"):
            copy(path,root/"paper"/folder/path.name)
for filename in ("README.md","recheck.sh"):
    copy(paper/"package"/filename,root/filename)
# Copy exact raw files referenced by a portable lock, including preceding revisions and review texts.
for source,dest in list(archive_paths.items()):
    if source.suffix!=".sha256":
        continue
    result=[]
    for line in source.read_text().splitlines():
        digest,path=line.split(maxsplit=1)
        original=(source.parent/path).resolve()
        if path.startswith("/"):
            if original not in archive_paths and original.is_relative_to(old):
                copy(original,root/"preceding_manuscripts"/original.relative_to(old))
            if original not in archive_paths and original.is_relative_to(author_root/".codex"/"attachments"):
                copy(original,root/"review_inputs"/original.parent.name/original.name)
            if original in archive_paths:
                path=os.path.relpath(archive_paths[original],dest.parent)
        result.append(f"{digest}  {path}")
    dest.write_text("\n".join(result)+"\n")
files=sorted(path for path in root.rglob("*") if path.is_file())
with (root/"MANIFEST.sha256").open("x") as manifest:
    for path in files:
        with path.open("rb") as f:
            digest=hashlib.file_digest(f,"sha256").hexdigest()
        manifest.write(f"{digest}  {path.relative_to(root)}\n")
print(f"Archived {len(files)} files")

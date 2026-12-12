#!/bin/bash
# build.sh <LANE> <OUTNAME> : PDF of one final thuyết minh (Claude, 12/12/2026); lualatex cache broken, tectonic works
set -e; D=$(cd "$(dirname "$0")" && pwd); L=$1; O=$2; W=/home/vantai/papers/r2/p3prop/W_$L
cp $W/out/THUYET_MINH.final.md $D/$O.md
cd $D && pandoc $O.md -o $O.pdf --pdf-engine=tectonic -H header_final.tex \
  -V mainfont="Times New Roman" -V monofont="Noto Sans Mono" -V fontsize=11pt -V geometry:a4paper -V geometry:margin=2cm -V lang=vi 2> $O.build.log
pdfinfo $O.pdf | grep Pages; grep -c "Missing character" $O.build.log || true

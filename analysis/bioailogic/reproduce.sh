#!/bin/sh
# Rebuild BioAILogic edition 1 in a fresh directory, following originals/SOURCES.md.
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
out=$(mktemp -d "${TMPDIR:-/tmp}/bioailogic.XXXXXXXX")
echo "Results directory $out"
python3 -c 'import sys,numpy,PIL; print("Python",sys.version.split()[0],"NumPy",numpy.__version__,"Pillow",PIL.__version__)'
python3 originals/verify.py
python3 originals/corpus/pairing.py inputs "$out/corpus"
for name in audit detail challenge; do
    python3 "originals/phrases/$name.py" inputs "$out/phrases"
done
python3 originals/phrases/gaps.py inputs/scans "$out/phrases"
python3 originals/plants/study.py inputs "$out/plants"
python3 originals/plants/extra.py inputs "$out/plants"
python3 originals/plants/geometry.py inputs inputs/scans inputs/register.json.gz "$out/plants"
mkdir "$out/pen"
python3 originals/pen/select_sites.py inputs/glyph-map.zip "$out/plants" "$out/pen/sample.csv"
cmp originals/pen/sample.csv "$out/pen/sample.csv"
python3 originals/pen/measure.py inputs/glyph-map.zip --out "$out/pen/letters.csv"
cmp originals/pen/letters.csv "$out/pen/letters.csv"
python3 originals/pen/ink.py inputs/glyph-map.zip inputs/scans --letters "$out/pen/letters.csv" --out "$out/pen/ink.csv"
cmp originals/pen/ink.csv "$out/pen/ink.csv"
python3 originals/pen/analyse.py "$out/pen"
python3 originals/spacing/select_sites.py "$out/plants/sites.csv" inputs/scans inputs/register.json.gz inputs/glyph-map.zip "$out/spacing"
cmp originals/spacing/sites.csv "$out/spacing/sites.csv"
cmp originals/spacing/scans.csv "$out/spacing/scans.csv"
python3 originals/spacing/compare.py "$out/spacing"
python3 originals/spacing/sensitivity.py "$out/spacing"
python3 originals/spacing/screen.py inputs/scans "$out/spacing"
count=0
for table in originals/*/*.csv; do
    name=${table#originals/}
    case "$name" in botany/*|phrases/scans.csv|pen/scans.csv|spacing/screen.csv) continue ;; esac
    cmp "$table" "$out/$name"
    echo "Identical $name"
    count=$((count+1))
done
echo "$count rebuilt tables matched byte for byte."

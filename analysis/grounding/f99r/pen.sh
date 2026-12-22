#!/bin/bash
# Neutral colour windows around the comparison plus neighbouring checks. Run in this folder.
set -eu
mkdir -p pen
while read -r sample scan x y;do
  vips crop ../../../images/${scan}_*.tif pen/"$sample.png" $((x-196)) $((y-112)) 392 224
done <<'LOCATIONS'
1 081 2186 552
2 175 761 177
3 066 711 1282
4 081 2096 568
5 175 815 176
6 081 2225 465
7 175 542 177
LOCATIONS

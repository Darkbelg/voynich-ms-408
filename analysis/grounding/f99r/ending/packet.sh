#!/bin/bash
set -eu
mkdir -p packet
while read -r i scan x y; do
  vips crop ../../../../images/${scan}_*.tif packet/$i.png $((x-140)) $((y-86)) 280 172
done <<'WINDOWS'
01 081 417 2836
02 080 886 564
03 079 1727 1337
04 175 815 176
05 081 2186 552
06 081 1828 518
07 082 2504 2630
08 083 1430 1419
09 031 818 1060
10 081 1535 395
WINDOWS

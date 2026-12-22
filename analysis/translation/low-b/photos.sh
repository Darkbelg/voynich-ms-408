#!/bin/bash
set -eu
cd "$(dirname "$0")"
photo=../../../images/178_100v_and_101r_1006249.tif
vipsthumbnail "$photo" --size 1700x950 -o "$PWD/page.jpg[Q=95]"
vips crop "$photo" 'left.jpg[Q=96]' 0 1960 3100 1340
vips crop "$photo" context.png 675 2400 1560 840
for pair in 'A 800 2570' 'B 1210 2740' 'C 1530 2740'; do
  read -r n x y <<< "$pair"
  vips crop "$photo" "$n.png" "$x" "$y" 440 250
  vips resize "$n.png" "$n-close.png" 4
done

#!/bin/bash
set -eu
cd "$(dirname "$0")"
for n in 161 162 163 164 175 176 177 178 179 180 181 182; do
  vipsthumbnail ../../parallel/plates/$n.jpg -s '1100x540' -o "$PWD/test-$n.jpg"
done
vips crop ../../../images/176_99v_1006247.tif top.jpg[Q=97] 340 30 2000 950
vips crop ../../../images/176_99v_1006247.tif middle.jpg[Q=97] 600 810 2000 810
vips crop ../../../images/176_99v_1006247.tif bottom.jpg[Q=97] 720 1520 2000 980
vips crop ../../../images/176_99v_1006247.tif near.png 1480 597 740 235
vips crop ../../../images/079_40r_1006152.tif f40r.jpg[Q=97] 140 1130 2210 480
vips crop ../../../images/188_105v_1006259.tif f105v.jpg[Q=97] 155 245 1930 473
vips crop ../../../images/180_101v_part_and_102r_1006251.tif F190.jpg[Q=97] 1870 125 955 1010
vips crop ../../../images/175_99r_1006246.tif F094.jpg[Q=97] 275 2310 1040 720
vips crop ../../../images/181_102v_part_1006252.tif leaf-labels.jpg[Q=97] 676 665 1730 808
vips crop ../../../images/180_101v_part_and_102r_1006251.tif V38.jpg[Q=97] 3610 1810 1610 870
vips crop ../../../images/162_88v_and_89r_1006233.tif V08.jpg[Q=97] 3960 1380 1030 812

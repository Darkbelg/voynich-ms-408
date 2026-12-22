#!/bin/bash
set -eu
cd "$(dirname "$0")"
for n in 083_42r_1006156 202_114v_1006273; do
  vipsthumbnail ../../../images/$n.tif --size 630x990 -o "$PWD/${n:0:3}-sheet.jpg[Q=95]"
done
vips crop ../../../images/083_42r_1006156.tif row.png 350 1270 1900 460
vips crop ../../../images/202_114v_1006273.tif paragraph.png 205 922 2050 510
vips crop ../../../images/202_114v_1006273.tif small.png 563 1155 355 65
vips resize small.png small5.png 5
vips crop ../../../images/083_42r_1006156.tif right.png 1845 1431 339 126
vips resize right.png right5.png 5
vips crop ../../../images/202_114v_1006273.tif initial.png 547 1154 130 127
vips resize initial.png initial7.png 7
vips crop ../../../images/083_42r_1006156.tif margin.png 1750 1311 500 452
vips resize margin.png margin2.png 2
if [ "${1:-}" = "--inspection" ]; then
vips crop ../../../images/202_114v_1006273.tif near.png 477 1060 470 213
vips resize near.png near3.png 3
for x in 420 815 1210 1605 1980; do
 vips crop ../../../images/083_42r_1006156.tif "$x.png" "$x" 1410 470 205
 vips resize "$x.png" "${x}x3.png" 3
done
fi

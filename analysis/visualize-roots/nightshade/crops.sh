#!/bin/sh
set -eu
cd "$(dirname "$0")"
pal=../../reproductive-tests/05-recipes/originals/pal
img=../../../images
vips crop "$pal/40v.jpg" list-66.png 846 1630 730 157
vips crop "$pal/41r.jpg" list-70.png 237 1525 739 270
vips crop "$img/180_101v_part_and_102r_1006251.tif" edge.png 4400 3015 666 297
vips crop "$img/183_103r_1006254.tif" next.png 1690 3000 596 293
vips crop "$img/180_101v_part_and_102r_1006251.tif" 'pair.jpg[Q=95]' 2860 1860 2270 1700
vips crop "$img/180_101v_part_and_102r_1006251.tif" 'lines.jpg[Q=96]' 2880 1852 2170 530
vips crop "$img/175_99r_1006246.tif" 'first-row.jpg[Q=94]' 255 95 2410 620
tmp=$(mktemp -d)
vips crop "$img/180_101v_part_and_102r_1006251.tif" "$tmp/panel.v" 2845 80 2390 3590
vips thumbnail "$tmp/panel.v" 'panel.jpg[Q=95]' 1040
vips crop "$img/180_101v_part_and_102r_1006251.tif" "$tmp/row.v" 2870 2170 2220 1380
vips thumbnail "$tmp/row.v" 'row.jpg[Q=94]' 830
vips crop "$img/180_101v_part_and_102r_1006251.tif" run-180.png 4530 1895 506 211
vips crop "$img/004_1v_1006077.tif" run-004.png 1547 2685 490 196
vips crop "$img/180_101v_part_and_102r_1006251.tif" common.png 3100 2068 530 136
vips thumbnail first-row.jpg row99.jpg 1000
vips thumbnail lines.jpg text.jpg 1060

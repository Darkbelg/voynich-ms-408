#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p details
# Rectangles in source pixels x y width height. No rescaling or colour adjustment.
vips crop books/originals/carrara-019-full.jpg details/padua4v.png 354 1070 901 371
vips crop books/originals/carrara-020-full.jpg details/padua5r.png 109 651 1087 647
vips crop books/originals/belluno-020-full.jpg details/belluno1v.png 680 611 685 600
vips crop books/originals/belluno-021-full.jpg details/belluno2r.png 153 126 1164 249
vips crop books/originals/belluno-021-full.jpg details/belluno2rt.png 145 1370 1208 228
vips crop books/originals/belluno-019-full.jpg details/belluno1r.png 110 939 1110 212
vips crop ../../images/127_70v_part_1006200.tif details/march.png 1743 1665 341 203
vips crop ../../images/128_70v_part_1006201.tif details/april.png 1565 1670 306 208
vips crop ../../images/129_71r_1006202.tif details/april2.png 1122 1780 315 233
vips crop ../../images/130_71v_and_72r_1006203.tif details/may.png 1200 1446 282 209
vips crop ../../images/130_71v_and_72r_1006203.tif details/may2.png 3008 1410 270 209
vips crop ../../images/206_116v_1006277.tif details/end.png 386 120 2080 507
for n in 09 11 13
do
    vips crop "../route-hands/north/sap/W262_0000${n}_sap.jpg" "details/amiens${n}.png" 335 249 533 161
done
vips crop ../route-hands/sources/michael/images/131b_o.jpg details/michael.png 55 42 649 94
vips crop ../medieval-reference/cases/german/originals/17r.jpg details/heidelberg.png 664 502 558 905

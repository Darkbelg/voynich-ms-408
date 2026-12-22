#!/bin/bash
set -eu
cd "$(dirname "$0")"
photo=../../../images/196_111v_1006267.tif
vipsthumbnail "$photo" --size 900x1290 -o "$PWD/page.jpg[Q=95]"
vips crop "$photo" context.jpg 75 2160 2500 770
vips crop "$photo" row.png 960 2375 1470 400
for x in 1040 1460 1880; do
    vips crop "$photo" "$x.png" "$x" 2430 550 258
    vips resize "$x.png" "$x-detail.png" 3
done
for x in 1135 1420 1700 1990; do
    vips crop "$photo" "$x.png" "$x" 2520 312 103
    vips resize "$x.png" "$x-fine.png" 6
done
for x in 1315 1670 1796 1956; do
    vips crop "$photo" "$x.png" "$x" 2510 160 112
    vips resize "$x.png" "$x-close.png" 8 --kernel nearest
done

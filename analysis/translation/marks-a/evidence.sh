#!/bin/sh
set -eu
cd "$(dirname "$0")"
a=../../../images/125_69r_1006198.tif
printf '%s  %s\n' 0156296ea7f24769087853ac01a9534d525568ebafe92a380bc24e4908f95d64 "$a" | sha256sum --check
vips thumbnail "$a" page.png 1180
vips crop "$a" context.png 885 710 1630 1610
vips crop "$a" target.png 1450 1220 610 465
vips zoom target.png detail.png 3 3
vips similarity target.png rotated.png --angle 30 --interpolate nearest
vips thumbnail context.png context-small.png 1150
vips crop rotated.png strip.png 55 289 621 156
vips zoom strip.png enlarged.png 3 3
vips rot enlarged.png reverse.png d180
vips crop "$a" tip.png 1400 1530 180 180
vips crop "$a" outer.png 1884 1283 124 145
vips zoom outer.png outer-detail.png 6 6

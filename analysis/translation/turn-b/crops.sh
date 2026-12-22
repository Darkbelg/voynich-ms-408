#!/bin/sh
set -eu
cd "$(dirname "$0")"
a=../../../images/088_44v_1006161.tif
b=../../../images/202_114v_1006273.tif
vips crop "$a" A-context.png 675 846 1430 700
vips crop "$a" A.png 1020 1125 803 180
vips crop "$b" B-context.png 1340 889 1260 602
vips crop "$b" B.png 1620 1120 967 155
vips crop "$b" C-context.png 1130 2500 1360 654
vips crop "$b" C.png 1340 2740 1040 154
vips crop "$a" A-core.png 1310 1150 590 125
vips crop "$b" B-core.png 1790 1135 474 128
vips crop "$b" C-core.png 1650 2750 455 134
for letter in A B C; do
    vips resize "$letter.png" "$letter-zoom.png" 2
    vips resize "$letter-core.png" "$letter-core-zoom.png" 3
done

#!/bin/bash
set -eu
large=${1:-}
cd "$(dirname "$0")"
for n in 007_3r_1006080 043_22r_1006116 172_95v_1006243; do
 vipsthumbnail ../../../images/$n.tif --size 635x825 -o "$PWD/${n:0:3}-page.jpg[Q=95]"
done
detail() {
 local name=$1
 local src=../../../images/$2.tif
 vips crop "$src" "$name-context.jpg[Q=96]" "$3" "$4" "$5" "$6"
 vips crop "$src" "$name.png" "$7" "$8" "$9" "${10}"
 if [ "${11:-}" = "--large" ]; then vips resize "$name.png" "$name-4.png" 4; fi
}
detail a 007_3r_1006080 270 1520 1540 602 644 1740 691 182 "${1:-}"
detail b 007_3r_1006080 795 2202 1434 557 1310 2370 421 175 "${1:-}"
detail c 043_22r_1006116 370 1610 1470 506 955 1792 405 183 "${1:-}"
detail d 172_95v_1006243 645 1005 1435 550 1110 1190 478 195 "${1:-}"
detail e 172_95v_1006243 925 401 1435 550 1365 605 515 210 "${1:-}"
detail f 172_95v_1006243 352 961 1095 552 510 1140 540 192 "${1:-}"
if [ "${1:-}" = "--large" ]; then
 for box in "a 217 40 242 126" "b 105 50 176 115" "c 135 34 212 129" "d 140 41 211 107"; do
 set -- $box
 vips crop "$1.png" "$1-z.png" "$2" "$3" "$4" "$5"
 vips resize "$1-z.png" "$1-6.png" 6
 done
fi
vips crop ../../../images/007_3r_1006080.tif neighbours.png 540 1743 874 186
vips crop ../../../images/172_95v_1006243.tif e-neighbours.png 1298 602 643 184
vips crop ../../../images/172_95v_1006243.tif f-neighbours.png 590 1140 612 187
vips crop ../../../images/172_95v_1006243.tif d-neighbours.png 1035 1160 658 190
vips crop ../../../images/007_3r_1006080.tif right-a.png 1180 1713 208 173
vips crop ../../../images/172_95v_1006243.tif right-d.png 1450 1153 242 200
if [ "$large" = "--large" ]; then
 vips resize right-a.png right-a-6.png 6
 vips resize right-d.png right-d-6.png 6
fi

#!/bin/bash
set -eu
cd "$(dirname "$0")"
declare -A scans
scans[46]=../../../images/046_23v_1006119.tif
scans[111]=../../../images/111_56r_1006184.tif
for s in 46 111; do
  vipsthumbnail "${scans[$s]}" --size 1050x1270 -o "$PWD/$s.jpg[Q=95]"
done
vips crop "${scans[46]}" context46.png 880 350 1250 890
vips crop "${scans[111]}" context111.png 110 340 1500 1510
for spec in '46 A 1360 475' '46 B 1220 860' '111 C 280 475' '111 D 930 1050' '111 E 470 1480'; do
  read -r s n x y <<< "$spec"
  vips crop "${scans[$s]}" "$n.png" "$x" "$y" 425 230
  vips resize "$n.png" "$n-large.png" 4
done

#!/bin/bash
set -eu
cd "$(dirname "$0")"
declare -A scans
scans[72]=../../../images/072_36v_1006145.tif
scans[186]=../../../images/186_104v_1006257.tif
scans[196]=../../../images/196_111v_1006267.tif
for s in 72 186 196; do
  vipsthumbnail "${scans[$s]}" --size 910x1140 -o "$PWD/$s.jpg[Q=95]"
done
vips crop "${scans[72]}" context72.png 0 1260 2849 560
vips crop "${scans[186]}" context186.png 0 105 2744 560
vips crop "${scans[196]}" context196.png 0 950 2666 560
for spec in '72 a 1840 1400' '72 b 2090 1400' '186 c 365 305' '186 d 2140 255' '196 e 480 1060' '196 f 2110 1125'; do
  read -r s n x y <<< "$spec"
  vips crop "${scans[$s]}" "$n.png" "$x" "$y" 425 230
  vips resize "$n.png" "$n-large.png" 4
done
for spec in 'a 130 66' 'b 255 33' 'c 140 46' 'd 200 44' 'e 179 56' 'f 187 49'; do
  read -r n x y <<< "$spec"
  vips crop "$n.png" "$n-tip.png" "$x" "$y" 120 103
  vips resize "$n-tip.png" "$n-tip-large.png" 6 --kernel nearest
done

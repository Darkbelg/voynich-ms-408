#!/bin/bash
set -eu
cd "$(dirname "$0")"
photos() {
  local n=$1 path="../../../images/$2.tif" x=$3 y=$4 a=$5 b=$6
  vipsthumbnail "$path" --size 830x1180 -o "$PWD/$n-page.jpg[Q=95]"
  vips crop "$path" "$n-context.jpg[Q=95]" 130 300 2250 715
  vips crop "$path" "$n.png" "$x" "$y" 960 362
  vips resize "$n.png" "$n-detail.png" 2
  for left in "$a" "$b"; do
    vips crop "$path" "$n-$left.png" "$left" "$((y+83))" 418 182
    vips resize "$n-$left.png" "$n-$left-fine.png" 4
  done
}
photos 199 199_113r_1006270 540 495 640 1000
photos 183 183_103r_1006254 980 546 1090 1450
for mark in '183_103r_1006254 1210 665' '183_103r_1006254 1530 665' '183_103r_1006254 1710 650' '199_113r_1006270 835 610' '199_113r_1006270 1110 610'; do
  read -r name x y <<< "$mark"
  vips crop "../../../images/$name.tif" "$x.png" "$x" "$y" 285 112
  vips resize "$x.png" "$x-close.png" 6 --kernel nearest
done
vips crop ../../../images/199_113r_1006270.tif 705.png 705 625 163 96
vips resize 705.png 705-close.png 9 --kernel nearest

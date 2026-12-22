#!/bin/bash
set -eu
cd "$(dirname "$0")"
photos() {
  local n=$1 path="../../../images/$2.tif" x=$3 y=$4 a=$5 b=$6
  vipsthumbnail "$path" --size 940x1060 -o "$PWD/$n-page.jpg[Q=95]"
  vips crop "$path" "$n-context.jpg[Q=95]" "$x" "$y" 1310 1100
  vips crop "$path" "$n.png" "$a" "$b" 780 780
}
photos 127 127_70v_part_1006200 1080 1570 1350 1830
photos 132 132_72v_part_1006205 750 1290 1060 1480
for pair in '127 147' '132 132'; do
  read -r n deg <<< "$pair"
  vips similarity "$n.png" "$n-up.png" --angle "$deg" --scale 2
  vips crop "$n-up.png" "$n-arc.png" 190 580 1720 955
done
for pair in '127 147' '132 132'; do
  read -r n deg <<< "$pair"
  vips crop "$n-arc.png" "$n-focus.png" 630 370 570 262
  vips resize "$n-focus.png" "$n-close.png" 3
  vips crop "$n-arc.png" "$n-before.png" 100 284 645 538
  vips crop "$n-arc.png" "$n-after.png" 948 305 683 548
  for zone in before after; do
    vips resize "$n-$zone.png" "$n-$zone-detail.png" 2
  done
done
for pair in '127 174 490 880 pre' '127 123 1190 870 post' '132 177 360 970 pre' '132 107 1100 915 post'; do
  read -r n deg x y zone <<< "$pair"
  vips similarity "$n.png" "$n-$zone.png" --angle "$deg" --scale 3 --interpolate nearest
  vips crop "$n-$zone.png" "$n-$zone-near.png" "$x" "$y" 1200 800
done
vips crop 132.png right.png 238 160 185 217
vips rot right.png right-upright.png d90
vips resize right-upright.png right-close.png 6
vips crop 132-pre.png 132-adj.png 430 660 1050 480
# Keep the original-size crops, two enlarged arcs with close views and relevant comparisons.
for n in 127 132; do
  rm -- "$n-up.png" "$n-before.png" "$n-after.png" "$n-before-detail.png" "$n-after-detail.png" "$n-focus.png" "$n-pre.png" "$n-post.png" "$n-pre-near.png" "$n-post-near.png"
done
rm -- right.png right-upright.png
vips crop 127.png edge.png 505 370 184 144
vips rot edge.png edge-up.png d180
vips resize edge-up.png edge-close.png 6
rm -- edge.png edge-up.png

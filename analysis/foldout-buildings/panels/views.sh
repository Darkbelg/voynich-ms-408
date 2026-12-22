#!/bin/sh
set -eu
cd "$(dirname "$0")"
src=../../../images/158_85v_and_86r_foldout_1006231.tif
work=$(mktemp -d)
trap 'rm -f -- "$work"/*.v && rmdir "$work"' EXIT
# x y width height in unrotated original pixels, then display rotations.
vips crop "$src" "$work/context.v" 5340 4560 2210 2440
vips rot "$work/context.v" "$work/turned.v" d270
vips thumbnail "$work/turned.v" 'surrounding.jpg[Q=93]' 1500 --height 1500
vips crop "$work/turned.v" base.png 460 575 1360 1090
vips rotate "$work/turned.v" "$work/aligned.v" 24
vips crop "$work/aligned.v" level.png 895 903 1136 1072
vips rot level.png reversed.png d180
vips crop reversed.png letters.png 379 375 674 396
vips crop "$work/aligned.v" "$work/wide.v" 881 930 1225 1008
vips thumbnail "$work/wide.v" 'garden.jpg[Q=95]' 850
vips crop "$src" "$work/tip.v" 6500 5720 435 423
vips rot "$work/tip.v" joint.png d270
vips crop "$src" "$work/between.v" 5920 5630 730 653
vips rot "$work/between.v" divider.png d270
vips crop "$src" "$work/compare.v" 5730 3160 745 877
vips rot "$work/compare.v" similar.png d90
vips crop "$src" top-tubes.png 2400 1770 655 741
vips crop "$src" centre-edge.png 3530 2240 914 489

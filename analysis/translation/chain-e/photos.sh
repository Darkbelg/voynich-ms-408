#!/bin/bash
set -eu
cd "$(dirname "$0")"
crop() {
 local n=$1 path=$2
 vipsthumbnail "../../../images/$path.tif" --size 690x935 -o "$PWD/$n-page.jpg[Q=95]"
 vips crop "../../../images/$path.tif" "$n-context.jpg[Q=95]" "$3" "$4" "$5" "$6"
 vips crop "../../../images/$path.tif" "$n.png" "$7" "$8" "$9" "${10}"
 vips resize "$n.png" "$n-detail.jpg[Q=97]" "${11}"
}
crop 102 102_51v_1006175 350 280 1870 892 735 526 665 338 3
crop 172 172_95v_1006243 285 272 1430 1030 462 498 660 351 3
crop 61 061_31r_1006134 900 654 1583 937 1320 947 655 337 3
vips crop 172.png late.png 93 100 245 126
vips resize late.png late-detail.png 6
vips crop 102.png early.png 168 90 223 171
vips resize early.png early-detail.png 6
vips crop 61.png leaf.png 30 110 385 165
vips resize leaf.png leaf-detail.png 5

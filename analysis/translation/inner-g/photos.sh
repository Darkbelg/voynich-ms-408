#!/bin/bash
set -eu
cd "$(dirname "$0")"
crop() {
 local n=$1 path=$2
 vips crop "../../../images/$path.tif" "$n-context.jpg[Q=95]" "$3" "$4" "$5" "$6"
 vips crop "../../../images/$path.tif" "$n.png" "$7" "$8" "$9" "${10}"
 vips resize "$n.png" "$n-detail.jpg[Q=97]" "${11}"
}
crop 102 102_51v_1006175 910 290 1505 875 1430 515 655 330 3
crop 131 131_72v_part_1006204 3700 2150 1320 1000 4080 2480 465 409 3
crop 172 172_95v_1006243 388 645 1410 900 705 937 630 320 3
vips similarity 131.png 131-view.jpg[Q=97] --angle=165 --scale=3 --background=230
vips crop 131.png 131-label.png 96 114 218 150
vips similarity 131-label.png 131-label-view.png --angle=165 --scale=5 --background=230
vips crop ../../../images/131_72v_part_1006204.tif 131-line.png 4060 2390 505 186
vips similarity 131-line.png 131-line-view.jpg[Q=97] --angle=165 --scale=3 --background=230
detail(){
 vips crop "$1.png" "$1-$2.png" "$3" "$4" "$5" "$6"
 vips resize "$1-$2.png" "$1-$2-large.jpg[Q=97]" 5
}
detail 102 upper 119 0 280 150
detail 102 middle 178 98 273 120
detail 102 lower 87 176 414 130
detail 172 upper 52 24 399 116
detail 172 middle 61 98 378 115
detail 172 lower 53 160 443 148
vips rot 131-label.png 131-invert.png d180
vips zoom 131-invert.png 131-nearest.png 5 5
vips crop ../../../images/102_51v_1006175.tif 102-before.png 1490 440 443 274
vips crop ../../../images/172_95v_1006243.tif 172-right.png 1080 970 360 265
vips resize 172-right.png 172-right-detail.jpg[Q=97] 3
vips crop ../../../images/131_72v_part_1006204.tif 131-focus.png 4264 2645 88 64
vips rot 131-focus.png 131-focus180.png d180
vips zoom 131-focus180.png 131-focus-view.png 10 10
vips crop ../../../images/102_51v_1006175.tif 102-focus.png 1684 654 111 64
vips zoom 102-focus.png 102-focus-view.png 7 7
vips crop ../../../images/172_95v_1006243.tif 172-focus.png 895 1061 178 64
vips zoom 172-focus.png 172-focus-view.png 6 6

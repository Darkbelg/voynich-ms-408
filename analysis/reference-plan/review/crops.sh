#!/bin/sh
set -eu
cd "$(dirname "$0")"
photo=../../../images/130_71v_and_72r_1006203.tif
temp=$(mktemp -d)
vips crop "$photo" arc.png 4840 398 970 752
detail() {
  vips crop "$photo" "$temp/$1.v" "$2" "$3" "$4" "$5"
  vips similarity "$temp/$1.v" "$temp/$1-r.v" --angle "$6" --scale 3
  vips gravity "$temp/$1-r.v" "$1.png" centre 404 233
}
detail first 5029 610 220 230 0
detail second 5300 642 220 220 -27
detail third 5526 838 240 220 -52
vips arrayjoin "first.png second.png third.png" three.png --across 3 --shim 7 --background '255 255 255'
vips crop "$photo" right.png 5490 860 800 950
wide() {
  vips crop "$photo" "$temp/$1.v" "$2" "$3" 320 316
  vips similarity "$temp/$1.v" "$temp/$1-r.v" --angle "$4" --scale 4
  vips gravity "$temp/$1-r.v" "$1.png" centre 932 360
}
wide fourth 5639 1008 -68
wide fifth 5650 1390 -93
vips arrayjoin "fourth.png fifth.png" two.png --across 1 --shim 7 --background '255 255 255'
prose() {
  path=$(echo ../../../images/"$1"_*.tif)
  vips crop "$path" "context-$2.png" "$(($3-178))" "$(($4-135))" 726 412
}
prose 053 27r 989 2665
prose 106 53v 1295 875
prose 109 55r 487 1114
prose 065 33r 1957 498
prose 086 43v 1909 1221
prose 022 10v 1704 717
prose 030 15v 867 1037
prose 046 23v 1444 538
prose 053 27r2 449 2485
# Equal scale, original orientation, no retouching or annotations.
vips crop context-43v.png "$temp/above.v" 160 128 282 139
vips crop context-23v.png "$temp/below.v" 160 126 282 139
vips arrayjoin "$temp/above.v $temp/below.v" "$temp/paired.v" --across 1 --shim 5 --background '255 255 255'
vips resize "$temp/paired.v" pair.png 2.5

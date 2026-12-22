#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p details
extract() {
  local scan=$1 id=$2 cx=$3 cy=$4 angle=$5
  local path=(../../../images/"$scan"_*.tif)
  local source=${path[0]}
  local w=780
  local left=$((cx-w/2))
  local top=$((cy-w/2))
  local right=$(vipsheader -f width "$source")
  if [ $((left+w)) -gt "$right" ]; then left=$((right-w)); fi
  vips crop "$source" details/"$id"-context.png "$left" "$top" "$w" "$w"
  vips rotate details/"$id"-context.png details/"$id"-whole.png "$(( (360-angle) % 360 ))"
  local tmp=details/"$id"-whole.png
  local tx=$(vipsheader -f width "$tmp")
  local ty=$(vipsheader -f height "$tmp")
  vips crop "$tmp" details/"$id".png $((tx/2-300)) $((ty/2-140)) 600 280
  unlink "$tmp"
  vips copy details/"$id"-context.png details/"$id"-context.jpg[Q=95]
  unlink details/"$id"-context.png
}
extract 127 127002017 2824 691 37
extract 130 130145011 8092 1672 103
extract 131 131129009 4633 2572 177
extract 134 134009008 728 1480 285
extract 129 129025003 1029 1940 221
extract 130 130153003 6054 948 298
extract 133 133005004 1828 2542 144
extract 130 130038019 3627 583 25
extract 130 130154003 6273 642 317
extract 133 133020003 1446 1590 51
extract 141 141043001 487 2785 0
extract 157 157020004 665 1690 0
extract 200 200017001 535 1173 0
extract 127 127028007 1567 2064 233
extract 129 129008011 533 2650 224
extract 130 130005008 1295 2310 193
extract 132 132024006 1110 1300 311
vips arrayjoin 'details/130145011.png details/131129009.png details/127002017.png details/141043001.png' comparison.jpg --across 2

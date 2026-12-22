#!/bin/bash
set -eu
cd "$(dirname "$0")"
source=../../../images/053_27r_1006126.tif
vipsthumbnail "$source" --size 1200x1450 -o "$PWD/page.jpg[Q=95]"
vips crop "$source" context.png 180 2340 1810 820
vips crop "$source" row.png 350 2550 1320 370
for spec in 'a 400' 'b 675' 'c 935' 'd 1180'; do
  read -r n x <<< "$spec"
  vips crop "$source" "$n.png" "$x" 2600 440 250
  vips resize "$n.png" "$n-large.png" 4
done

#!/bin/sh
set -eu
cd "$(dirname "$0")"
img=../../../../images
vips crop "$img"/067_34r_1006140.tif f34r.png 940 380 720 380
vips crop "$img"/068_34v_1006141.tif f34v.png 1280 430 720 380
vips crop "$img"/091_46r_1006164.tif f46r.png 900 625 720 380
vips crop "$img"/091_46r_1006164.tif f46r-second.png 100 980 720 380
for scan in 067 068 091; do
    vips thumbnail "$img"/"${scan}"_*.tif "$scan".jpg 900
done
vips extract_area f34r.png low-r.png 167 133 210 110
vips extract_area f34v.png low-v.png 181 143 210 110
vips extract_area f46r.png low-46.png 197 130 210 110
vips extract_area f46r-second.png low-46b.png 116 135 210 110
for n in r v 46 46b; do vips resize "low-$n.png" "zoom-$n.png" 4 --kernel nearest; done
vips crop "$img"/062_31v_1006135.tif f31v.png 1540 485 790 390
vips extract_area f31v.png low-31.png 238 105 310 160
vips resize low-31.png zoom-31.png 3 --kernel nearest

#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p details
for spec in '205 100 1110 600 350' '196 420 2680 600 350' '201 120 1250 600 350' '195 100 1880 2300 422' '132 660 2090 830 730' '199 50 565 1230 390' '162 5790 1810 1610 815' '201b 60 510 1080 360'; do
  set -- $spec
  vips crop ../../images/${1%b}_*.tif details/$1.png $2 $3 $4 $5
done
vips crop ../../images/184_*.tif details/184.png 480 1430 1100 495

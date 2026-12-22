#!/bin/sh
set -eu
cd "$(dirname "$0")"
scan=../../../images/180_101v_part_and_102r_1006251.tif
printf '%s  %s\n' da5cddbda9eb2c0b5356ad1ffb1bec1aaeb58f0397da7f56a6166af668409df5 "$scan" | sha256sum --check
vips thumbnail "$scan" page.png 1900
vips crop "$scan" context.png 5000 2000 1910 1250
vips crop "$scan" target.png 5820 2580 370 210
vips zoom target.png detail.png 5 5
vips crop "$scan" direct.png 5524 2280 160 103
vips crop "$scan" cup.png 5952 2360 185 104
vips crop "$scan" crossing.png 5945 2315 120 75
vips crop "$scan" cup-leg.png 5750 2370 180 104

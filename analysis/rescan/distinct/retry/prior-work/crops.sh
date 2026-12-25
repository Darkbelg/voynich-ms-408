#!/bin/sh
# Photographic details for review, run from this directory. Coordinates from the earlier pair search.
set -eu
mkdir -p details
src=../../../../../images
vips crop "$src/204_115v_1006275.tif" details/f115v.png 0 2390 2676 462
vips crop "$src/204_115v_1006275.tif" details/row37.png 1870 2414 493 216
vips crop "$src/204_115v_1006275.tif" details/row40.png 1300 2620 512 210
vips crop "$src/175_99r_1006246.tif" details/f99r.png 420 42 1420 420
vips crop "$src/066_33v_1006139.tif" details/f33v.png 520 1070 1250 423

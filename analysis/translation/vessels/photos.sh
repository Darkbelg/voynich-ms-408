#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Literal portions of the ordinary TIFFs, in original pixels. x, y, width, height.
vips crop ../../../images/175_99r_1006246.tif V22.png 235 2535 314 305
vips crop ../../../images/101_51r_1006174.tif f51r.png 1360 1350 365 245
vips crop ../../../images/175_99r_1006246.tif F085-F086.png 1780 1075 475 257
vips crop ../../../images/180_101v_part_and_102r_1006251.tif V37.png 2852 1295 294 218
vips crop ../../../images/152_83v_1006225.tif f83v.png 1010 1000 325 259
vips crop ../../../images/180_101v_part_and_102r_1006251.tif V38.png 2876 2070 335 242
vips crop ../../../images/176_99v_1006247.tif V24.png 405 1150 289 260
vips crop ../../../images/079_40r_1006152.tif f40r.png 1845 1345 392 212
vips crop ../../../images/188_105v_1006259.tif f105v.png 1255 500 355 220

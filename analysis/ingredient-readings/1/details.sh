#!/bin/sh
set -eu
source=../../../images/164_89v_part_and_90r_1006235.tif
vips crop "$source" context.png 0 0 3360 1850
vips crop "$source" line.png 450 1300 2700 222
vips crop "$source" pair.png 2440 1300 620 230
vips crop "$source" row2.png 2450 1170 420 224
vips crop "$source" row7.png 1980 1495 500 248
vips crop "$source" row8.png 970 1560 505 266
vips crop "$source" labels.png 1760 485 1280 354

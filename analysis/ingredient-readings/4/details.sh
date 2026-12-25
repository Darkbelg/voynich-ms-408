#!/bin/sh
set -eu
vips crop ../../../images/196_*.tif r17.png 570 927 950 381
vips crop ../../../images/196_*.tif r42.png 1200 2410 1130 347
vips crop ../../../images/172_*.tif r13.png 770 1090 730 318
vips crop ../../../images/204_*.tif r37.png 1560 2310 980 420
vips crop ../../../images/204_*.tif r40.png 1170 2540 865 330
vips resize r42.png /tmp/large42.png 2
vips crop /tmp/large42.png centre.png 770 220 504 190

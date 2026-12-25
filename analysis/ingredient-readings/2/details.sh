#!/bin/sh
set -eu
vips crop ../../../images/066_*.tif f33v.png 1140 1140 950 408
vips crop ../../../images/079_*.tif f40r.png 250 730 1140 412
vips crop ../../../images/201_*.tif f114r.png 1600 1180 990 398
vips crop ../../../images/136_*.tif f75v.png 1300 1995 900 354

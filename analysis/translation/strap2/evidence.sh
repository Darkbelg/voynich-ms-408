#!/bin/sh
set -eu
cd "$(dirname "$0")"
a=../../../images/175_99r_1006246.tif
b=../../../images/107_54r_1006180.tif
printf '%s  %s\n' 65a9e79c833c16dc44137ab15424d645833a1b08a6e1e46ae5b63fe12061a065 "$a" 630e4e4e417644bee445f9c6ea8d0f3a5f77e4acc89866ef160d6f5e1455956d "$b" | sha256sum --check
vips thumbnail "$a" page175.png 870
vips crop "$a" context175.png 1520 1320 1180 795
vips crop "$a" line175.png 2280 1670 245 115
vips zoom line175.png detail175.png 6 6
vips thumbnail "$b" page107.png 870
vips crop "$b" context107.png 285 220 1710 690
vips crop "$b" right107.png 1410 380 465 425
vips zoom right107.png detail107.png 3 3
vips crop "$b" line107.png 1693 622 120 105
vips zoom line107.png close107.png 6 6
vips crop "$a" target175.png 2298 1694 123 105
vips zoom target175.png close175.png 6 6

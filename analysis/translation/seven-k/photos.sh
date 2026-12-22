#!/bin/bash
set -eu
cd "$(dirname "$0")"
crop() {
 local n=$1 path=$2
 vips crop "../../../images/$path.tif" "$n-context.jpg[Q=95]" "$3" "$4" "$5" "$6"
 vips crop "../../../images/$path.tif" "$n.png" "$7" "$8" "$9" "${10}"
 vips resize "$n.png" "$n-detail.jpg[Q=97]" "${11}"
}
crop a 178_100v_and_101r_1006249 3400 1940 1850 1070 3910 2290 780 273 3
crop b 043_22r_1006116 420 1660 1500 875 745 1915 539 237 4
vips crop a.png a-mid.png 283 58 303 112
vips resize a-mid.png a-large.png 5
vips crop b.png b-mid.png 195 30 334 151
vips resize b-mid.png b-large.png 5
vips crop b.png tail.png 389 54 136 100
vips resize tail.png tail-detail.png 8
vips crop a.png cups.png 15 105 165 101
vips resize cups.png cups-detail.png 6

#!/bin/bash
# Optional original-colour details, in source pixels and orientation. Requires libvips.
set -eu
cd "$(dirname "$0")"
mkdir -p details
detail() {
  local n="$1"
  shift
  vips crop ../../../images/"${n}"_*.tif "details/${n}.png" "$@"
}
detail 202 975 930 1000 300
detail 203 750 1900 900 315
detail 157 2240 2300 520 580
detail 151 1630 1030 500 380
detail 204 400 240 650 335
detail 149 1690 1030 500 380
detail 160 250 2200 520 580
detail 206 395 250 520 375

#!/usr/bin/env bash
# All windows in original pixels. These panels are comparisons across locations.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
image_window() {
  local scan="$1" out="$2"
  local input=( "../../../images/"${scan}_*.tif )
  shift 2
  vips crop "${input[0]}" "$work/$out.v" "$@"
}
combine() {
  local out="$1" columns="$2"
  shift 2
  local inputs=()
  for f in "$@"; do inputs+=("$work/$f.v"); done
  vips arrayjoin "${inputs[*]}" "$out" --across "$columns" --shim 9 --background 248
}
image_window 175 r69 607 100 445 460
image_window 175 r88 686 1660 445 460
image_window 176 r98 1256 108 445 460
combine red-roots.png 3 r69 r88 r98
image_window 175 c19 226 198 328 215
image_window 175 c21 245 1900 328 215
image_window 176 c23 337 646 328 215
combine associated.png 3 c19 c21 c23
image_window 175 row2 210 1030 2420 470
image_window 175 row3 210 1690 2420 470
combine two-rows.png 1 row2 row3
image_window 181 c43 344 2050 340 226
image_window 187 p105 1564 2403 340 226
combine f105r.png 2 c43 p105
image_window 175 a 644 113 271 159
image_window 176 b 1338 252 271 159
image_window 149 c 1544 2611 271 159
combine divided.png 3 a b c
image_window 175 top1 170 90 2460 820
image_window 176 top2 220 50 2460 820
combine top-rows.jpg[Q=95] 1 top1 top2
image_window 175 endA 1760 332 604 507
image_window 176 endB 337 126 604 507
combine edges.png 2 endA endB
image_window 175 repeatA 1895 536 278 186
image_window 176 repeatB 528 144 278 186
combine details.png 2 repeatA repeatB
image_window 175 in1 234 231 304 185
image_window 176 in2 351 663 304 185
image_window 175 out1 1874 543 304 185
image_window 176 out2 509 146 304 185
combine pair.png 2 in1 in2 out1 out2
image_window 176 continuous 1275 570 624 310
vips copy "$work/continuous.v" by-hole.png
image_window 175 row2a 227 1030 1255 470
image_window 175 row3a 227 1690 1255 470
combine row-starts.png 1 row2a row3a

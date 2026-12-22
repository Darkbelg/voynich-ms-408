#!/bin/sh
set -eu
cd "$(dirname "$0")"
printf '%s  %s\n' 594cd69ecfe59c6c61b1109b8837003e45edcf4d779d15a268c83e47950f66a5 ../../../images/141_78r_1006214.tif 78005ed6fa01c2794692ba2b63122c14fe3cb276326a29cffba1d0ff426c023a ../../../images/148_81v_1006221.tif f2c76b69e9e84542e150a9d1ba8ba5a2906c0a8fb17eef29e26a6ff29bb807d5 ../../../images/102_51v_1006175.tif d4807a896310267ed674979b9ce29d98d108d09b4b5a86c0cf09b0a7a227ad23 ../../../images/105_53r_1006178.tif | sha256sum --check
while read -r n x y w h cx cy
do
   set -- ../../../images/"$n"_*.tif
   vips thumbnail "$1" "page$n.jpg[Q=93]" 810
   vips crop "$1" "context$n.png" "$cx" "$cy" 1280 710
   vips crop "$1" "target$n.png" "$x" "$y" "$w" "$h"
   vips zoom "target$n.png" "detail$n.png" 7 7
done <<'WINDOWS'
141 1751 2210 152 103 1290 1840
148 919 876 140 78 420 535
102 1190 782 161 133 560 440
105 961 2567 161 108 415 2215
WINDOWS
while read -r n x y w h
do
    set -- ../../../images/"$n"_*.tif
    vips crop "$1" "line$n.png" "$x" "$y" "$w" "$h"
    vips zoom "line$n.png" "expanded$n.png" 4 4
done <<'WINDOWS'
141 1685 2153 290 206
148 851 838 365 170
102 1090 730 353 221
105 875 2490 333 220
WINDOWS

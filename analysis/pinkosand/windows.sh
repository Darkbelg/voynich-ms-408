#!/bin/sh
# Make lossless inspection windows. Coordinates are left, top, width, height.
set -eu
cd "$(dirname "$0")"
mkdir -p details
window() {
    target=$1
    scan=$2
    shift 2
    vips crop ../../images/"$scan"_*.tif "details/$target.png" "$@"
}
window plant 049 320 258 1740 540
window death 049 966 302 204 168
window cross 049 456 578 204 168
window short 147 573 996 330 174
window first 003 1705 411 330 174
window long 049 816 468 330 174
window ring 130 5126 1147 330 174
window first-context 003 470 305 1980 488
window bath 147 275 180 1795 1120
window twins 130 4630 800 1250 1150
window margin 052 2270 845 500 356
window wheel 124 3020 2160 460 448
window opening 147 884 730 940 215
window duplicate 147 402 938 835 202
window first-tem 049 790 328 215 145
window next-tem 049 1267 328 215 145
window third-tem 049 1517 480 215 145
window star-row 123 2620 1510 1790 540
window star-face 123 3250 645 580 580
window ring-face 156 3900 1450 600 600
window stars 123 2460 300 2050 2550
window rosette 156 3033 520 2418 2670
# Render narrow excerpts of the printed examples, including both sides of page breaks.
section() {
    pdftoppm -scale-to 3800 -f "$2" -l "$2" -singlefile -png \
        -x "$3" -y "$4" -W "$5" -H "$6" originals/levitov.pdf "details/$1"
}
section print-vid 37 2020 2407 327 143
section print-death 73 1158 332 94 147
section print-line1 41 1258 1337 900 194
section sixth-line 41 1897 1353 241 142
section sixth-list 41 480 1921 272 126
section fifth-list 41 469 1861 915 104
section line16-list 47 577 660 838 89
section print-line5 42 345 3040 1150 151
section drawing-line5 34 1174 1153 547 64
section print-name 43 816 1260 225 128
section print-first 102 1723 2500 180 136
section print-long 73 515 3025 677 70

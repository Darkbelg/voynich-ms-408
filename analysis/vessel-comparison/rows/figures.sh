#!/usr/bin/env bash
# Colour comparisons. x y width height are original Yale pixels.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
window() {
    local scan="$1" id="$2"
    local input=( "../../../images/"${scan}_*.tif )
    shift 2
    vips crop "${input[0]}" "$work/$id.v" "$@"
}
combine() {
    local out="$1" columns="$2"
    shift 2
    local panels=()
    for f in "$@"; do panels+=("$work/$f.v"); done
    vips arrayjoin "${panels[*]}" "$work/$out.v" --across "$columns" --shim 12 --background 248
}
show() {
    vipsthumbnail "$work/$1.v" -s "$2" -o "$PWD/$1.jpg[Q=95]"
}
window 176 single 355 2270 2405 1380
window 175 reverse 167 2240 2500 1420
window 180 other 2795 130 2455 1595
show single 1210x760
show reverse 1210x760
show other 1210x850
window 175 ca 268 2609 260 195
window 176 cb 449 2560 260 195
window 175 ea 581 2415 320 195
window 176 eb 2142 2970 320 195
combine comparison 2 ca cb ea eb
vips copy "$work/comparison.v" comparison.png
window 178 ec 1126 682 320 195
window 175 ed 259 2948 320 195
combine beginnings 2 ea eb ec ed
vips copy "$work/beginnings.v" beginnings.png
window 177 leaf1 210 1315 2400 1110
window 180 leaf2 362 883 2400 748
vips join "$work/leaf1.v" "$work/leaf2.v" "$work/leaves.v" vertical --shim 14 --background 248
show leaves 1280x1085
window 178 blue1 6200 2285 1200 1255
window 180 blue2 1740 1315 1140 1255
combine blue 2 blue1 blue2
show blue 980x600
window 162 x1 435 1090 2380 910
window 182 x2 368 1670 2380 957
combine distant 1 x1 x2
show distant 1160x1010
window 175 n1 970 96 650 685
window 176 n2 570 85 650 685
combine neighbours 2 n1 n2
show neighbours 920x555
window 178 h1 685 65 2230 1030
window 178 h2 2890 65 2230 1030
combine top 1 h1 h2
show top 1080x1100

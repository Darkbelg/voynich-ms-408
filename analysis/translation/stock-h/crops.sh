#!/bin/sh
set -eu
cd "$(dirname "$0")"
p=../../../images/131_72v_part_1006204.tif
vips resize "$p" page.png 0.235
vips crop "$p" context.png 4070 1910 1210 1210
vips crop "$p" arc.png 4400 2420 570 240
vips resize arc.png arc-zoom.png 2
vips rot context.png context-upright.png d180
vips rot arc.png arc-upright.png d180
vips resize arc-upright.png arc-upright-zoom.png 3
vips crop "$p" earlier.png 4770 2255 407 333
vips rotate earlier.png earlier-upright.png 220
vips resize earlier-upright.png earlier-zoom.png 2
vips crop "$p" later.png 4100 2380 460 260
vips rotate later.png later-upright.png 160
vips resize later-upright.png later-zoom.png 2
zoom() {
  vips crop "$p" "$1-source.png" "$2" "$3" "$4" "$5"
  vips rotate "$1-source.png" "$1-turn.png" "$6"
  vips resize "$1-turn.png" "$1.png" 5
}
zoom high 4695 2450 272 154 199
zoom low 4445 2500 269 116 182
zoom next 4270 2430 218 150 163
zoom prior 4932 2310 195 213 222
vips crop "$p" joint.png 4470 2515 170 100
vips rot joint.png joint-upright.png d180
vips resize joint-upright.png joint-zoom.png 8
zoom b-tail 4698 2466 106 124 196

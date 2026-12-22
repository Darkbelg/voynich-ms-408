#!/bin/sh
set -eu
cd "$(dirname "$0")"
p=../../../images/126_69v_and_70r_1006199.tif
vips crop "$p" left.png 0 0 2800 3876
vips resize left.png panel.png 0.4
vips crop "$p" A-context.png 725 1450 1260 1160
vips crop "$p" B-context.png 1570 600 1190 1140
vips crop "$p" A.png 1070 1840 620 440
vips crop "$p" B.png 1900 915 545 465
vips resize A.png A-zoom.png 2
vips resize B.png B-zoom.png 2
vips crop "$p" hub.png 1280 1120 1240 1240
turn() {
  name=$1
  shift
  vips crop "$p" "$name-source.png" "$1" "$2" "$3" "$4"
  vips rotate "$name-source.png" "$name-turned.png" "$5"
  vips resize "$name-turned.png" "$name-zoom.png" 3
}
turn A1 1150 1915 261 172 20
turn A2 1340 2000 230 193 35
turn A3 1438 2138 180 153 53
turn B1 1970 995 177 184 259
turn B2 2110 1070 179 221 246
turn B3 2270 1125 171 189 228
turn A2wide 1355 1950 290 240 35
turn A0 1130 1750 300 180 9
turn B0 1875 1040 137 210 272
vips crop "$p" inner.png 1580 1440 620 615
vips resize inner.png inner-zoom.png 2
vips crop "$p" SW.png 1610 1760 290 240
vips crop "$p" NE.png 1900 1460 250 250
vips resize SW.png SW-zoom.png 4
vips resize NE.png NE-zoom.png 4
vips crop "$p" end.png 1488 2005 95 94
vips resize end.png end-zoom.png 10
vips rotate end.png end-turned.png 36
vips resize end-turned.png end-turned-zoom.png 8

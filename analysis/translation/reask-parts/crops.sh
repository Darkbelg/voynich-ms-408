#!/bin/bash
set -eu
cd "$(dirname "$0")"
vips crop ../../../images/176_99v_1006247.tif top.jpg[Q=95] 330 0 2370 900
vips crop ../../../images/178_100v_and_101r_1006249.tif narrow.jpg[Q=95] 1310 1320 1670 1410
vips crop ../../../images/179_101v_part_1006250.tif right.jpg[Q=95] 240 510 2030 1070
vips crop ../../../images/180_101v_part_and_102r_1006251.tif left.jpg[Q=95] 330 680 2580 1160
vips crop ../../../images/162_88v_and_89r_1006233.tif spread.jpg[Q=95] 1560 1975 1480 1730
vips crop ../../../images/175_99r_1006246.tif red.jpg[Q=95] 280 0 1300 860
vips crop ../../../images/066_33v_1006139.tif together.jpg[Q=95] 325 975 1175 600
vips crop ../../../images/077_39r_1006150.tif apart.jpg[Q=95] 960 545 1220 545

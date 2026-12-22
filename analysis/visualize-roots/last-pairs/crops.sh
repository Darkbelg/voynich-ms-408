#!/bin/sh
set -eu
cd "$(dirname "$0")"
img=../../../images
vips crop "$img/180_101v_part_and_102r_1006251.tif" 'root213.jpg[Q=95]' 6783 2890 1131 503
vips crop "$img/045_23r_1006118.tif" 'root23.jpg[Q=95]' 212 2779 2358 704
vips crop "$img/181_102v_part_1006252.tif" leaf222.png 805 749 427 406
vips crop "$img/109_55r_1006182.tif" leaf55.png 204 1735 585 472
vips crop "$img/109_55r_1006182.tif" right55.png 1348 1760 647 418
vips crop "$img/180_101v_part_and_102r_1006251.tif" ink213.png 6910 2716 328 124
vips crop "$img/181_102v_part_1006252.tif" ink222.png 875 963 213 98
vips crop "$img/182_102v_part_1006253.tif" leaf240.png 1490 1785 465 305

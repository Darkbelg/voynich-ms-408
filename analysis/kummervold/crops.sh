#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p plates
vips crop ../../images/136_75v_1006209.tif plates/band.png 1100 585 830 330
vips crop ../../images/136_75v_1006209.tif plates/interior.png 1180 2261 1030 320
vips crop ../../images/135_75r_1006208.tif plates/repeat.png 370 895 2110 420
vips crop ../../images/154_84v_1006227.tif plates/pool.png 515 2100 1370 430
vips crop ../../images/051_26r_1006124.tif plates/stems.png 880 748 1040 530
# Matched windows for the focused comparison. No resampling.
vips crop ../../images/136_75v_1006209.tif plates/band-detail.png 1277 620 460 210
vips crop ../../images/136_75v_1006209.tif plates/interior-detail.png 1461 2295 460 210
vips crop ../../images/135_75r_1006208.tif plates/repeat-detail.png 474 980 460 210
vips crop ../../images/154_84v_1006227.tif plates/pool-detail.png 742 2176 460 210

#!/bin/sh
# Lossless windows on existing Yale scans, left top width height in pixels.
set -eu
a=../../images/200_113v_1006271.tif
vips crop "$a" star10.png 175 575 910 515
vips crop "$a" star21.png 185 1230 910 360
vips crop "$a" stars.png 215 2470 1170 772
vips crop "$a" above200.png 215 2680 1170 562
vips crop "$a" row10.png 215 713 584 130
vips crop "$a" row21.png 247 1362 584 130
vips crop "$a" row45.png 312 2788 584 130
vips crop "$a" row47.png 306 2921 584 138
vips arrayjoin 'row10.png row21.png row45.png row47.png' openings.png --across 1 --shim 6 --background '255 255 255'
vips crop ../../images/203_115r_1006274.tif first.png 55 60 1360 545
vips crop ../../images/198_112v_1006269.tif check.png 745 225 1800 415
vips crop ../../images/198_112v_1006269.tif detail.png 1460 360 930 165
vips crop ../../images/193_108r_1006264.tif control.png 195 1875 2190 470
vips crop ../../images/193_108r_1006264.tif triplet.png 835 1975 1040 230
vips crop ../../images/170_94v_and_95r_1006241.tif above170.png 5320 385 1310 650
vips crop ../../images/193_108r_1006264.tif star193.png 60 1360 970 435
vips crop ../../images/194_108v_1006265.tif star194.png 165 250 970 510
vips crop ../../images/194_108v_1006265.tif full194.png 260 40 2350 785
vips crop ../../images/204_115v_1006275.tif star204.png 1320 90 948 375

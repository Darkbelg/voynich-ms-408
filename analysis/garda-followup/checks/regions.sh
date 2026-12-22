# All coordinates are in the original Yale scans, x,y,w,h, top left origin.
cd "$(dirname "$0")" || exit 1
set -e
page=../../../images/136_75v_1006209.tif
vips crop "$page" top.png 325 255 2270 845
vips crop "$page" band.png 298 1000 2100 1010
vips crop "$page" below.png 352 1840 2190 917
vips crop "$page" bottom.png 417 2600 2048 827
vips crop ../../../images/153_84r_1006226.tif other.png 200 160 2280 818
vips crop "$page" far-right.png 2260 1820 526 1620
vips crop "$page" adjacent.png 1535 312 484 282
vips crop "$page" near.png 2100 2445 570 240
vips crop "$page" top-left.png 885 370 665 327
vips crop "$page" onset.png 1670 1390 302 255
vips crop ../../../images/153_84r_1006226.tif third.png 900 307 400 359
vips crop "$page" left.png 60 290 526 3130
vips crop "$page" end.png 1980 1440 418 412
vips crop ../../../images/153_84r_1006226.tif end84.png 1760 260 702 454
vips crop "$page" two.png 683 1250 360 443
vips crop ../../../images/149_82r_1006222.tif check82r.png 378 2350 536 634
vips crop ../../../images/151_83r_1006224.tif check83r.png 399 2565 569 485
vips crop ../../../images/150_82v_1006223.tif check82v-a.png 1940 247 729 680
vips crop ../../../images/150_82v_1006223.tif check82v-b.png 1300 2540 661 676
vips crop ../../../images/148_81v_1006221.tif check81v.png 1670 245 1050 722
vips crop ../../../images/140_77v_1006213.tif check77v.png 1540 1300 871 516
vips crop "$page" p3.png 986 1381 204 94
vips crop "$page" p8.png 1787 1486 204 94
vips crop ../../../images/148_81v_1006221.tif p81.png 2321 653 204 94
vips crop "$page" area75.jpg[Q=91] 346 1030 2020 897
vips crop ../../../images/148_81v_1006221.tif area81.jpg[Q=94] 1530 351 1100 489
vips crop ../../../images/140_77v_1006213.tif area77.jpg[Q=94] 1374 1326 1100 489
for n in 75 81 77;do vips thumbnail "area$n.jpg" "ctx$n.jpg[Q=85,strip]" 1050; done

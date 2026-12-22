#!/bin/sh
set -eu
cd "$(dirname "$0")"
scan139=../../../images/139_77r_1006212.tif
scan140=../../../images/140_77v_1006213.tif
scan142=../../../images/142_78v_1006215.tif
printf '%s  %s\n' c95aeafb795a25d00cd5bcd975d5f798450faa420d9d0fd72e463cb86ab443df "$scan139" 06a1c08d8a609acf2a06fb2864d20e078c5c56aad9caf4d259a3f02c9f8df245 "$scan140" c1dc9f4aceb6b7fdaa65963b8c98d4be9c3ece6255d7d9a30acc44036cd98c9c "$scan142" | sha256sum --check
vips crop "$scan139" surrounding139.png 160 1020 1520 560
vips crop "$scan140" surrounding140.png 540 630 1560 680
vips crop "$scan142" surrounding142.png 1080 390 1630 640
vips crop "$scan139" line139.png 650 1230 690 150
vips crop "$scan140" line140.png 980 960 600 150
vips crop "$scan142" line142.png 1510 650 690 150
for i in 139 140 142
do
    vips zoom line"$i".png zoom"$i".png 3 3
done
vips crop "$scan140" continuation.png 1454 975 175 114

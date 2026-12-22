#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p views
src=../../images/158_85v_and_86r_foldout_1006231.tif
vips thumbnail "$src" views/whole.jpg 1981 --height 1817
vips rot views/whole.jpg views/left.jpg d270
turn_detail() {
  name=$1
  angle=$2
  size=$3
  shift 3
  vips crop "$src" "views/$name.v" "$@"
  vips rot "views/$name.v" "views/$name-turn.v" "$angle"
  vips thumbnail "views/$name-turn.v" "views/$name.png" "$size" --height "$size" --size down
  unlink "views/$name.v"
  unlink "views/$name-turn.v"
}
turn_detail both d270 1480 5080 450 2270 2620
turn_detail triangle d180 725 6310 1780 685 1105
turn_detail fork d90 750 5740 925 660 800
turn_detail across d0 950 2580 5450 1090 970
turn_detail border d270 940 5730 4950 1290 1480
turn_detail bridge d180 900 5980 1680 1320 1670
turn_detail star d180 1050 6220 180 1340 850
turn_detail other d180 910 1520 4210 1080 950
turn_detail spires d180 490 6380 2195 490 490
turn_detail turret d180 370 6480 1650 370 370
turn_detail fort d90 490 5830 1030 490 490
turn_detail far d0 810 2690 5580 810 810
turn_detail panels d270 780 5750 5100 1250 1250
turn_detail empty d180 720 1480 2060 968 960

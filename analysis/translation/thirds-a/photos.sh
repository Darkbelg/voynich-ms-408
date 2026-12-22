#!/bin/bash
set -eu
cd "$(dirname "$0")"
crop() {
 local n=$1 path=$2
 vips crop "../../../images/$path.tif" "$n-context.jpg[Q=95]" "$3" "$4" "$5" "$6"
 vips crop "../../../images/$path.tif" "$n.png" "$7" "$8" "$9" "${10}"
 if [ "${11}" = "0" ]; then return; fi
 vips similarity "$n.png" "$n-view.jpg[Q=96]" --angle="${11}" --scale="${12}" --background=230
}
crop a 130_71v_and_72r_1006203 3250 1100 970 1160 3500 1430 375 530 -110 2.5
crop b 130_71v_and_72r_1006203 5090 1740 955 720 5410 1960 420 385 -145 3
crop c 130_71v_and_72r_1006203 5180 1060 880 820 5570 1350 166 355 -90 4
crop d 131_72v_part_1006204 3840 1220 955 925 4225 1470 221 484 90 3
crop e 132_72v_part_1006205 398 1930 885 953 630 2340 370 350 130 3
detail() {
 local n=$1 path=$2
 vips crop "../../../images/$path.tif" "$n-small.png" "$3" "$4" "$5" "$6"
 vips similarity "$n-small.png" "$n-detail.png" --angle="$7" --scale="$8" --background=230
}
detail a 130_71v_and_72r_1006203 3550 1750 158 165 -130 5
detail b 130_71v_and_72r_1006203 5555 2095 144 129 -145 6
detail d 131_72v_part_1006204 4255 1634 107 172 70 7
detail e 132_72v_part_1006205 733 2470 150 163 130 6
detail right-d 131_72v_part_1006204 4304 1450 192 221 52 4
detail right-e 132_72v_part_1006205 598 2311 204 218 130 4
detail hook-a 130_71v_and_72r_1006203 3760 1487 110 137 -100 6
detail end-e 132_72v_part_1006205 749 2460 97 108 136 10
detail edge-d 131_72v_part_1006204 4250 1808 111 168 90 4
detail edge-a 130_71v_and_72r_1006203 3700 1704 262 245 -135 3
detail start-a 130_71v_and_72r_1006203 3610 1298 132 225 -90 4
detail end-a 130_71v_and_72r_1006203 3400 1850 202 174 -135 4

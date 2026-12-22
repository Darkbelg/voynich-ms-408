#!/bin/bash
set -eu
cd "$(dirname "$0")"
for n in 138_76v_1006211 155_85r_part_part_of_85-86_foldout_1006228; do
  vipsthumbnail ../../../images/$n.tif --size 750x1000 -o "$PWD/${n:0:3}-sheet.jpg[Q=95]"
done
vips crop ../../../images/138_76v_1006211.tif row138.png 345 906 2360 460
vips crop ../../../images/155_85r_part_part_of_85-86_foldout_1006228.tif row155.png 192 526 2130 445
detail() {
  local file=$1
  if [ "$file" = "138" ]; then file="138_76v_1006211"; else file="155_85r_part_part_of_85-86_foldout_1006228"; fi
  vips crop "../../../images/$file.tif" "$2.png" "$3" "$4" "$5" "$6"
  if [ "${7:-}" = "--large" ]; then vips resize "$2.png" "$2-x.png" 3; fi
}
detail 138 first 1270 1020 675 230 "${1:-}"
detail 138 centre 1875 985 452 244 "${1:-}"
detail 138 end 2305 981 397 221 "${1:-}"
detail 155 opening 223 593 432 248 "${1:-}"
detail 155 later 800 630 476 257 "${1:-}"
detail 155 last 1715 604 502 314 "${1:-}"
if [ "${1:-}" = "--large" ]; then
 for pair in 'first 118 68 202 123' 'opening 82 66 197 99' 'last 144 114 218 123' 'later 125 71 208 133'; do
  set -- $pair
  vips crop "$1.png" "$1-z.png" "$2" "$3" "$4" "$5"
  vips resize "$1-z.png" "$1-6.png" 6
 done
fi

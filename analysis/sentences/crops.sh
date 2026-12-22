#!/bin/sh
# Windows in the Yale colour TIFFs, in original pixels. Keep overlays separate.
set -eu
cd "$(dirname "$0")"
mkdir -p details
crop() {
    # one file per catalogue number
    set -- "../../images"/"$1"_*.tif "$2" "$3" "$4" "$5" "$6"
    vips crop "$1" "details/$2" "$3" "$4" "$5" "$6"
}
crop 200 'rows.jpg[Q=91,strip]' 200 135 2370 866
crop 200 end03.png 1380 315 166 94
crop 200 end06.png 1218 482 166 94
crop 200 end09.png 1484 633 166 94
crop 200 end12.png 1213 805 166 94
crop 200 openings.png 237 655 603 357
crop 187 'offset.jpg[Q=94,strip]' 100 380 2450 1040
crop 187 near.png 298 979 1098 228
crop 005 'above.jpg[Q=94,strip]' 370 385 1770 711
crop 005 'below.jpg[Q=94,strip]' 370 2320 2070 738
crop 005 upper.png 404 422 386 197
crop 005 lower.png 437 2371 386 197
crop 005 inside.png 1786 2452 386 197
crop 023 '11r.jpg[Q=96,strip]' 1050 515 714 322
crop 137 '76r.jpg[Q=96,strip]' 1430 1880 670 320
crop 186 '104v.jpg[Q=96,strip]' 1180 856 685 350
crop 079 'stem.jpg[Q=94,strip]' 110 865 2380 730
crop 194 'other.jpg[Q=94,strip]' 355 152 2230 733
crop 194 opening5.png 423 391 603 290
crop 200 'more.jpg[Q=93,strip]' 229 706 2290 793
crop 200 continuation.png 1570 397 950 387
crop 192 'hook.jpg[Q=93,strip]' 288 2033 2230 1031
crop 192 opening37.png 379 2250 607 247
crop 200 opening21.png 310 1317 562 241
crop 204 interior.png 1488 146 604 267

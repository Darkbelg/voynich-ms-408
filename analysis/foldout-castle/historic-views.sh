#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d ./historic-XXXXXX)
trap 'rm -f "$work"/page-000.jpg; rmdir "$work"' EXIT
# Native 1296 x 1846 page scans, figures 18 and 29. No colour adjustment.
for p in 18 25; do
  pdfimages -f "$p" -l "$p" -j originals/keller.pdf "$work/page"
  if [ "$p" = 18 ]; then
    vips crop "$work/page-000.jpg" 'views/riva-1822.jpg[Q=97]' 196 199 851 650
  else
    vips crop "$work/page-000.jpg" 'views/sirmione-1822.jpg[Q=97]' 270 1136 848 539
  fi
done
vips crop views/riva-1822.jpg views/riva-wall.png 412 266 260 111
vips crop originals/trient/*Norden_2.jpg 'views/trento-north.jpg[Q=97]' 140 1180 995 500

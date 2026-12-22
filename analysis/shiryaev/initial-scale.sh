#!/bin/bash
# Run in analysis/shiryaev with libvips. Preserve original pixel scale.
set -eu
src=../../images/200_113v_1006271.tif
dest=$(mktemp -d)
{
echo '<svg xmlns="http://www.w3.org/2000/svg" width="634" height="730"><rect width="100%" height="100%" fill="#faf8f3"/><g font-family="DejaVu Sans" font-size="16" font-weight="bold" fill="#204844">'
echo '<text x="12" y="30">Line</text><text x="76" y="30">First G7</text><text x="354" y="30">Later on the same line</text>'
y=118
for r in 10 21 45 47 7; do
echo "<text x=\"21\" y=\"$y\">$r</text>"
y=$((y+136))
done
echo '</g></svg>'
} > "$dest/labels.svg"
vips svgload "$dest/labels.svg" "$dest/base.v"
vips extract_band "$dest/base.v" "$dest/0.v" 0 --n 3
i=0
while read -r ink x y; do
  vips crop "$src" "$dest/$ink.v" "$x" "$y" 270 128
  vips insert "$dest/$i.v" "$dest/$ink.v" "$dest/$((i+1)).v" $((76+278*(i%2))) $((47+136*(i/2)))
  i=$((i+1))
done <<'PAIRS'
200010001 380 696
200010051 2208 594
200021001 412 1346
200021031 1694 1306
200045001 477 2783
200045032 1583 2790
200047001 471 2919
200047036 2083 2916
200007001 372 511
200007037 1592 469
PAIRS
vips copy "$dest/10.v" initial-scale.png

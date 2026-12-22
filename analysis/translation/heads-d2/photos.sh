#!/bin/bash
set -eu
cd "$(dirname "$0")"
photo=../../../images/178_100v_and_101r_1006249.tif
vipsthumbnail "$photo" --size 1720x920 -o "$PWD/page.jpg[Q=95]"
vips crop "$photo" 'context.jpg[Q=95]' 3890 1440 2230 1330
vips crop "$photo" upper.png 4380 1670 1180 560
vips crop "$photo" lower.png 4380 2180 1180 470
for pair in 'upper 4470 1680' 'upper 4930 1680' 'lower 4470 2220' 'lower 4930 2220'; do
  read -r name x y <<< "$pair"
  vips crop "$photo" "$name-$x.png" "$x" "$y" 600 460
  vips resize "$name-$x.png" "$name-$x-close.png" 3
  rm -- "$name-$x.png"
done
for pair in '4650 2325' '4930 2325' '5160 2310' '5130 1908' '5050 2022' '4625 1820'; do
  read -r x y <<< "$pair"
  vips crop "$photo" "$x.png" "$x" "$y" 319 182
  vips resize "$x.png" "$x-fine.png" 5 --kernel nearest
  rm -- "$x.png"
done
for pair in '5170 2400' '5139 2320' '5170 1998' '5010 2432'; do
  read -r x y <<< "$pair"
  vips crop "$photo" "$x-$y.png" "$x" "$y" 170 130
  vips resize "$x-$y.png" "$x-$y-zoom.png" 8
  rm -- "$x-$y.png"
done

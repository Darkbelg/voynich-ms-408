#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p plates
for n in 115 116 159 160 161 175 176; do vips thumbnail ../../images/${n}_*.tif plates/s$n.jpg 315; done
vips arrayjoin 'plates/s115.jpg plates/s116.jpg plates/s159.jpg plates/s160.jpg plates/s161.jpg plates/s175.jpg plates/s176.jpg' plates/small.jpg --across 4 --shim 5 --background 230
for n in 115 116 159 161 175 176; do
    f=(../../images/${n}_*.tif)
    vips crop "${f[0]}" plates/$n.png 0 0 "$(vipsheader -f width "${f[0]}")" 1430
done

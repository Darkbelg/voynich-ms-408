#!/bin/bash
# usage: crop.sh name tile left top width height
T=./analysis/cappelli/work/tiles
vips crop $T/$2.jpg $1-c.png $3 $4 $5 $6 >>log.txt 2>&1
vips resize $1-c.png $1.png 4 >>log.txt 2>&1
rm -f $1-c.png

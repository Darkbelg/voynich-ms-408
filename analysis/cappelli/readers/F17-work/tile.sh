#!/bin/bash
# usage: tile.sh scanpage...   -> d<NNNN>-a.jpg (top half) and -b.jpg (bottom half, overlapping)
J=./analysis/cappelli/work/jp2
O=./analysis/cappelli/readers/F17-work
for n in "$@"; do
  p=$(printf "%04d" $n)
  f=$J/lexiconabbreviat29capp_$p.jp2
  w=$(vipsheader -f width $f); h=$(vipsheader -f height $f)
  hh=$(( h/2 + 60 ))
  vips crop $f $O/d$p-a.jpg[Q=88] 0 0 $w $hh >> $O/log.txt 2>&1
  vips crop $f $O/d$p-b.jpg[Q=88] 0 $(( h - hh )) $w $hh >> $O/log.txt 2>&1
done

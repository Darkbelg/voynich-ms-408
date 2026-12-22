#!/bin/bash
set -eu
cd "$(dirname "$0")"
list=( $(awk '$2~/^[WC]/ {print $1}' observations.txt) )
for ((a=0;a<${#list[@]};a+=6)); do
 files=()
 for n in "${list[@]:a:6}"; do
  vipsthumbnail "tmp/y$n.png" --size 465x425 -o "$PWD/tmp/d$n.jpg[Q=97]"
  files+=("tmp/d$n.jpg")
 done
 echo $a "${list[@]:a:6}"
 vips arrayjoin "${files[*]}" "tmp/ygrid$a.jpg[Q=96]" --across 3 --hspacing 469 --vspacing 429 --halign centre --valign centre --shim 1 --background 235
done

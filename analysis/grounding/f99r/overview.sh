#!/bin/bash
# From the project root. Ordinary Yale colour plates at original dimensions.
set -eu
dest=analysis/grounding/f99r/sheets
mkdir -p "$dest"
vips crop analysis/parallel/plates/175.jpg "$dest/first.jpg[Q=96]" 533 98 568 502
while IFS=, read -r id n label panel x y right bottom extra; do
  [[ $id = H* ]] || continue
  plate=$(printf "analysis/parallel/plates/%03d.jpg" "$n")
  vips crop "$plate" "$dest/$id.v" "$x" "$y" $((right-x)) $((bottom-y))
  vips thumbnail "$dest/$id.v" "$dest/$id.jpg[Q=94]" 340 --height=450
  unlink "$dest/$id.v"
done <analysis/plant-label-index/herbal.csv
for i in {0..8}; do
  list=''
  for j in {1..16}; do
    code=$((16*i+j))
    if ((code<=134)); then
      list="$list $(printf "$dest/H%03d.jpg" "$code")"
    fi
  done
  vips arrayjoin "${list# }" "$dest/overview$((i+1)).jpg[Q=95]" --across=4 --shim=7 --halign=centre --valign=centre --hspacing=340 --vspacing=450 --background='240 240 240'
done

#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p tmp
for a in {1..241..20}; do
  files=()
  for ((n=a;n<a+20 && n<=241;n++)); do
    id=$(printf "F%03d" "$n")
    if [ -e "../../herbal-index/views/$id.jpg" ]; then
      vipsthumbnail "../../herbal-index/views/$id.jpg" --size 290x261 -o "$PWD/tmp/$id.jpg[Q=93]"
    else
      vips black "tmp/$id.jpg" 40 40 --bands 3
    fi
    files+=("tmp/$id.jpg")
  done
  vips arrayjoin "${files[*]}" "tmp/$a.jpg[Q=92]" --across 5 --hspacing 292 --vspacing 263 --halign centre --valign centre --shim 1 --background 235
done

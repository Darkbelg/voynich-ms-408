#!/bin/bash
set -eu
cd "$(dirname "$0")"/..
mkdir -p margins
for n in {183..201} 204 205; do
  file=(../../images/"${n}"_*.tif)
  vips crop "${file[0]}" margins/"$n".png 0 0 840 "$(vipsheader -f height "${file[0]}")"
done

#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p details
vips resize ../medieval-reference/cases/german/originals/17r.jpg details/month.jpg 0.46
vips resize ../medieval-reference/cases/english/derived/passage.png details/cam.jpg 0.38
for n in 199 205 197 200; do
    vips resize ../../images/${n}_*.tif details/$n.jpg 0.19
done

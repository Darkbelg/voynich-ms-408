#!/bin/bash
set -eu
cd "$(dirname "$0")"
vips crop ../../../images/176_99v_1006247.tif context.jpg[Q=95] 70 650 1370 1170
vips crop ../../../images/176_99v_1006247.tif native.png 420 1180 280 195
vips resize native.png detail.png 4

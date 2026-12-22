#!/bin/bash
set -eu
cd "$(dirname "$0")"
vips crop ../../../images/176_99v_*.tif small.png 790 610 1120 830
vips crop ../../../images/094_47v_*.tif large.png 1600 249 1087 900
vips crop ../../../images/176_99v_*.tif row.png 433 825 1474 510

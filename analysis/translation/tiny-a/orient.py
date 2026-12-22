"""Reproduce the outward views with libvips. Angles in degrees clockwise from right."""
import math
from pathlib import Path
import tempfile
import subprocess as sp
import hashlib

BASE = Path(__file__).resolve().parent
SCAN = BASE.parents[2] / "images/124_68v_1006197.tif"
ANGLES = {"N": -107, "NE": -61, "E": -15, "SE": 31, "S": 79,
          "SW": 130, "W": 176, "NW": -143}
def make(label, a):
    x = round(6854 + 690 * math.cos(math.radians(a)))
    y = round(1698 + 690 * math.sin(math.radians(a)))
    def vips(*args):
        sp.run(["vips", *map(str, args)], check=True)
    with tempfile.TemporaryDirectory(dir=BASE) as folder:
        raw = Path(folder) / "raw.v"
        row = Path(folder) / "row.v"
        vips("crop", SCAN, raw, x-400, y-400, 800, 800)
        vips("similarity", raw, row, "--angle="+str(-a), "--scale=2", "--interpolate=bicubic")
        c = int(sp.check_output(["vipsheader","-f","width",row]))//2
        vips("crop",row,BASE/(label+".png"),c-610,c-250,1220,500)
if __name__ == "__main__":
    assert hashlib.sha256(SCAN.read_bytes()).hexdigest()=="87147dba0dc8eb00168061906d1567309f7c503df9c1961d18ffcc7c812840e7"
    for label, angle in ANGLES.items():
        make(label,angle)

"""Reproduce the ordinary colour details offline with Python 3 and Pillow."""
import csv
import hashlib
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
# Left, top, right, bottom in the original TIFF, then magnification.
DETAILS = {
    72: {
        "c72": (1490,1210,2670,1860,1),
        "r72": (1890,1360,2510,1650,3),
        "l72d": (1945,1470,2060,1575,8),
        "r72d": (2353,1452,2470,1570,8),
    },
    186: {
        "c186": (150,200,2700,610,1),
        "l186": (420,295,835,530,4),
        "r186": (2080,255,2550,555,4),
        "r186d": (2358,323,2417,381,8),
    },
    196: {
        "c196": (160,935,2610,1520,1),
        "l196": (540,1060,925,1320,5),
        "r196": (2080,1085,2510,1390,4),
        "l196d": (668,1138,805,1206,8),
        "r196d": (2320,1192,2449,1267,8),
    },
}

def main():
    with (ROOT / "index.csv").open(newline="") as handle:
        for record in csv.DictReader(handle):
            scan = int(record["order"])
            if scan not in DETAILS:
                continue
            path = ROOT / record["file"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
                raise ValueError(f"Original differs from index for {path}")
            with Image.open(path) as src:
                src.resize((src.width // 5, src.height // 5)).save(HERE / f"p{scan}.png")
                for name, (*box, scale) in DETAILS[scan].items():
                    im = src.crop(tuple(box))
                    mode = Image.Resampling.NEAREST if scale == 8 else Image.Resampling.BICUBIC
                    im.resize((im.width * scale, im.height * scale), mode).save(HERE / (name + ".png"))

if __name__ == "__main__":
    main()

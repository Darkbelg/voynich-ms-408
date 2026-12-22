"""Reproduce the local colour windows from the two checksummed Yale photographs."""
import csv
import hashlib
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
WINDOWS = {
    175: {
        "context": ((1580, 1240, 2702, 2200), 1),
        "detail": ((2210, 1620, 2510, 1830), 5),
        "ruler": ((2300, 1695, 2420, 1760), 10),
    },
    107: {
        "passage": ((240, 300, 2150, 900), 1),
        "context": ((1400, 0, 2793, 1100), 1),
        "read0": ((1450, 410, 1850, 810), 3),
        "read1": ((1000, 380, 1450, 810), 3),
        "read2": ((320, 340, 1000, 800), 2),
        "detail0": ((1150, 480, 1270, 590), 8),
        "detail1": ((1690, 605, 1820, 730), 8),
        "detail2": ((1700, 530, 1840, 620), 8),
        "detail3": ((1095, 560, 1255, 645), 8),
    },
}


def ruler(i, b, k):
    j = Image.new("RGB", (i.width + 64, i.height + 44), "white")
    j.paste(i, (32, 22))
    d = ImageDraw.Draw(j)
    for x in range(b[0], b[2], 5):
        t = 32 + (x - b[0]) * k
        d.text((t - 11, 4), str(x), fill="black")
        d.line((t, 16, t, 21), fill="black")
    for y in range(b[1], b[3], 5):
        t = 22 + (y - b[1]) * k
        d.text((2, t - 6), str(y), fill="black")
        d.line((26, t, 31, t), fill="black")
    return j


def main():
    with (ROOT / "index.csv").open() as f:
        rows = {int(row["order"]): row for row in csv.DictReader(f)}
    with (OUT / "sources.tsv").open() as f:
        sources = {int(row["scan"]): row for row in csv.DictReader(f, delimiter="\t")}
    for scan, windows in WINDOWS.items():
        row, source = rows[scan], sources[scan]
        path = ROOT / row["file"]
        assert path.resolve() == (OUT / source["local"]).resolve()
        assert row["yale_original_url"] == source["original"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row["sha256"] == source["sha256"]
        with Image.open(path) as a:
            locator = a.copy()
            locator.thumbnail((800, 1000))
            locator.save(OUT / f"{scan}-locator.png")
            for name, (box, scale) in windows.items():
                crop = a.crop(box)
                if scale > 1:
                    crop = crop.resize((crop.width * scale, crop.height * scale), 0)
                if name == "ruler":
                    crop = ruler(crop, box, scale)
                crop.save(OUT / f"{scan}-{name}.png")


if __name__ == "__main__":
    main()

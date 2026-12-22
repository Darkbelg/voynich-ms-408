"""Rebuild the f3r opening plate from the ordinary local Yale TIFFs."""
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
SCANS = HERE.parents[3] / "images"
BOXES = [
    ("A", 7, 335, 515), ("B", 7, 305, 1575),
    ("C", 7, 335, 1925), ("D", 7, 300, 2190),
    ("A2", 7, 365, 635), ("A8", 7, 355, 1055),
    ("D3", 7, 350, 2365), ("C right", 7, 1860, 1930),
    ("4r upper", 9, 420, 395), ("4r lower", 9, 405, 807),
]


def main():
    plate = Image.new("RGB", (900, 990), "white")
    draw = ImageDraw.Draw(plate)
    for scan, name in [(7, "007_3r_1006080.tif"), (9, "009_4r_1006082.tif")]:
        with Image.open(SCANS / name) as page:
            for i, (label, number, x, y) in enumerate(BOXES):
                if scan != number:
                    continue
                u, v = i % 2 * 450, i // 2 * 198
                draw.text((u + 5, v + 2), f"{label}    {scan:03}    {x}, {y}", fill="#252525")
                plate.paste(page.crop((x, y, x + 445, y + 175)), (u, v + 20))
    plate.save(HERE / "openings.jpg", quality=96, subsampling=0)


if __name__ == "__main__":
    main()

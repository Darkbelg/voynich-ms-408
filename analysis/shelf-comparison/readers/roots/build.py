"""Rebuild the two inspection sheets from the local source images."""
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[3]
SHELF = PROJECT / "analysis/manuscript-shelf"


def pages():
    with (PROJECT / "index.csv").open() as source:
        yale = {int(r["order"]): PROJECT / r["file"] for r in csv.DictReader(source)}
    with (SHELF / "views.tsv").open() as source:
        wellcome = {
            int(r["view"]): SHELF / r["image"]
            for r in csv.DictReader(source, delimiter="\t")
            if r["id"] == "mejce2xx"
        }
    return wellcome, yale


def pair(name, height, left, right):
    panels = []
    for path, box, label in (left, right):
        with Image.open(path) as page:
            crop = page.crop(box)
        size = (int(height * crop.width / crop.height), height)
        panels.append((crop.resize(size, Image.Resampling.LANCZOS), label))
    width = sum(panel.width for panel, _ in panels) + 42
    sheet = Image.new("RGB", (width, height + 62), "#f8f6f1")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("DejaVuSans.ttf", 20)
    x = 14
    for panel, label in panels:
        draw.text((x, 13), label, fill="#222d34", font=font)
        sheet.paste(panel, (x, 48))
        x += panel.width + 14
    sheet.save(HERE / name, quality=94)


if __name__ == "__main__":
    w, y = pages()
    pair(
        "fan.jpg", 790,
        (w[100], (480, 820, 1440, 2020), "Wellcome MS.574   ·   f46v   ·   view 100"),
        (y[182], (1910, 75, 2730, 1210), "Yale MS 408   ·   f102v   ·   scan 182"),
    )
    pair(
        "pair.jpg", 660,
        (w[106], (165, 360, 1495, 1950), "Wellcome MS.574   ·   f49v   ·   view 106"),
        (y[179], (470, 65, 1820, 924), "Yale MS 408   ·   f101v   ·   scan 179"),
    )

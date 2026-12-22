"""Rebuild the two photographic comparisons from the project root."""
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
SHELF = Path("analysis/manuscript-shelf")
RUNS = Path("analysis/dictionary/10-review/visual/symbols/current/words.tsv")
PAPER = "#fbfaf7"
TITLE = "#1d3432"
CAPTION = "#374842"
FONT = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"


def months(images):
    with (SHELF / "views.tsv").open() as source:
        penn = next(row for row in csv.DictReader(source, delimiter="\t")
                    if row["id"] == "ljs226" and row["view"] == "9")
    page = Image.new("RGB", (1620, 954), PAPER)
    draw = ImageDraw.Draw(page)
    font = ImageFont.truetype(FONT, 24)
    bold = ImageFont.truetype(BOLD, 26)
    draw.text((24, 16), "Penn LJS 226  ·  view 9", font=bold, fill=TITLE)
    draw.text((450, 18), "Pisces, Aries and Taurus   /   Lower left of the wheel turned clockwise 128°",
              font=font, fill=CAPTION)
    wheel = Image.open(SHELF / penn["image"]).rotate(
        -128, resample=Image.Resampling.BICUBIC, center=(620, 730), fillcolor=PAPER)
    arc = wheel.crop((147, 162, 1090, 404))
    page.paste(arc.resize((1570, 403), Image.Resampling.LANCZOS), (25, 66))
    draw.text((24, 496), "Yale MS 408  ·  scans 127–130", font=bold, fill=TITLE)
    for i, (scan, left, top, size, folio) in enumerate([
        (127, 1630, 1460, 660, "70v"), (128, 1370, 1360, 640, "70v"),
        (129, 960, 1460, 640, "71r"), (130, 1130, 1220, 520, "71v"),
        (130, 2940, 1150, 540, "72r")
    ]):
        x = 25 + 316 * i
        crop = Image.open(images[scan]).crop((left, top, left + size, top + size))
        page.paste(crop.resize((306, 306), Image.Resampling.LANCZOS), (x, 548))
        draw.text((x, 872), f"{scan}   f. {folio}", font=font, fill=TITLE)
        draw.text((x, 906), f"({left}, {top})   {size} px", font=font, fill=CAPTION)
    page.save(HERE / "months.jpg", quality=95)


def faces(images):
    page = Image.new("RGB", (1296, 1090), PAPER)
    draw = ImageDraw.Draw(page)
    font = ImageFont.truetype(FONT, 16)
    bold = ImageFont.truetype(BOLD, 23)
    draw.text((18, 10), "Yale 121   ·   f. 67r, right   ·   Clockwise from the red crescent just left of noon",
              font=bold, fill=TITLE)
    draw.text((18, 42), "Each photograph is turned for reading. Each position gives the label centre "
              "in original pixels, the counterclockwise turn and the ink numbers.", font=font, fill=CAPTION)
    groups = {s: [] for s in (85, 89, 93, 97, 101, 105, 109, 113, 118, 123, 127, 131)}
    with RUNS.open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            if row["scan"] == "121" and int(row["segment"]) in groups:
                groups[int(row["segment"])].append(row)
    image = Image.open(images[121])
    for i, runs in enumerate(groups.values()):
        angle = int(runs[0]["rotation"])
        left, top, right, bottom = zip(*(map(int, row["box"].split()) for row in runs))
        x = (min(left) + max(right)) // 2
        y = (min(top) + max(bottom)) // 2
        numbers = [int(k) for row in runs for k in row["ink"].split()]
        a = 18 + (i % 4) * 320
        b = 77 + (i // 4) * 335
        patch = image.crop((x - 255, y - 255, x + 255, y + 255))
        turned = patch.rotate(angle, resample=Image.Resampling.BICUBIC)
        page.paste(turned.crop((105, 84, 405, 350)), (a, b))
        draw.text((a, b + 271), f"{i+1}     ({x}, {y})   {angle:+d}°", font=font, fill=TITLE)
        draw.text((a, b + 296), f"{min(numbers)}–{max(numbers)}", font=font, fill=CAPTION)
    page.save(HERE / "faces.jpg", quality=95)


if __name__ == "__main__":
    with Path("index.csv").open() as source:
        scans = {int(row["order"]): row["file"] for row in csv.DictReader(source)}
    faces(scans)
    months(scans)

"""Reproduce the two-scale comparison from Yale scan 134."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
scan = Image.open(HERE.parents[2] / "images/134_73v_1006207.tif").convert("RGB")
plate = Image.new("RGB", (1010, 1810), "#faf8f3")
draw = ImageDraw.Draw(plate)
font = ImageFont.truetype("DejaVuSans.ttf", 20)
rows = [
    ("A", 27, 1523, 551, 0),
    ("B", 28, 1799, 549, 0),
    ("C", 45, 2401, 1635, 90),
    ("D", 54, 1073, 1237, -49),
]
for i, (letter, segment, x, y, angle) in enumerate(rows):
    pic = scan.crop((x - 540, y - 540, x + 540, y + 540))
    if angle:
        pic = pic.rotate(angle, resample=Image.Resampling.BICUBIC)
    top = 450 * i
    plate.paste(pic.crop((251, 124, 829, 956)).resize((289, 416)), (10, top + 36))
    plate.paste(pic.crop((455, 488, 625, 592)).resize((680, 416)), (315, top + 36))
    draw.text((316, top + 6), f"{letter}       f73v        134{segment:03}001–006",
              fill="#33251b", font=font)
plate.save(HERE / "labels.png")

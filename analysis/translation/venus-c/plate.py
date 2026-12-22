"""Generate the three continuous details from full-resolution local Yale TIFFs."""
from pathlib import Path
import csv
from PIL import Image, ImageDraw, ImageFont

here = Path(__file__).resolve().parent
repo = here.parents[2]
with (repo / 'index.csv').open() as source:
    files = {int(r['order']): repo/r['file'] for r in csv.DictReader(source)}

plate = Image.new("RGB", (1320, 1300), "#faf8f3")
draw = ImageDraw.Draw(plate)
font = ImageFont.truetype("DejaVuSans.ttf", 22)
rows = [
    (7, "f3r        7020024–028", (1370, 2240, 1890, 2396), 0),
    (43, "f22r      43015001–005", (1540, 1710, 2060, 1866), 0),
    (130, "f72r      130207001–005", (6450, 660, 7170, 1290), -26)
]
for i, (n, tag, box, angle) in enumerate(rows):
    with Image.open(files[n]) as source:
        pic = source.crop(box).convert("RGB")
    if angle:
        pic = pic.rotate(angle, resample=Image.Resampling.BICUBIC).crop((100, 234, 620, 390))
    top = 432*i
    draw.text((10, top+7), tag, fill="#33251b", font=font)
    plate.paste(pic.resize((1300, 390)), (10, top+38))
plate.save(here / 'plate.png')

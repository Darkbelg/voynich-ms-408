"""Make the photographic detail sheet and check the local evidence."""
import csv
import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
with (HERE / 'sources.tsv').open() as records:
    for row in csv.DictReader(records, delimiter='\t'):
        path = HERE / row['local_path']
        assert path.stat().st_size == int(row['bytes'])
        with path.open('rb') as source:
            assert hashlib.file_digest(source, 'sha256').hexdigest() == row['sha256']

prague = Image.open(HERE / 'originals/253r.jpg')
plants = Image.open(HERE.parents[2] / 'images/074_37v_1006147.tif')
stars = Image.open(HERE.parents[2] / 'images/183_103r_1006254.tif')
sheet = Image.new('RGB', (1100, 770), '#faf8f3')
draw = ImageDraw.Draw(sheet)

def label(x, y, value, size=21, bold=False):
    font = ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)
    draw.text((x, y), value, font=font, fill='#163834')

def detail(x, y, source, box, scale, caption):
    crop = source.crop(box)
    enlarged = crop.resize((crop.width * scale, crop.height * scale), Image.Resampling.BICUBIC)
    sheet.paste(enlarged, (x, y))
    label(x, y + 168, caption, 17)

label(30, 20, 'Emmaus, Prague  ·  1416', 25, True)
label(565, 20, 'Yale MS 408', 25, True)
for y in (71, 294, 517):
    draw.line((30,y,1070,y), fill='#c5c6bf',width=2)
detail(30, 88, prague, (229,102,296,129), 6, 'f253r, column 1, line 1  ·  narrow waist')
detail(565, 88, plants, (1130,1975,1276,2029), 3, 'f37v, row 18  ·  G64 at 74018009')
detail(30, 311, prague, (164,184,239,211), 6, 'f253r, column 1, line 4  ·  cap above two legs')
detail(565, 311, stars, (679,377,831,431), 3, 'f103r, row 4  ·  G3 at 183004013')
detail(30, 534, prague, (182,209,254,236), 6, 'f253r, column 1, line 5  ·  joined uprights')
detail(565, 534, plants, (1180,1983,1420,2064), 2, 'f37v, row 18  ·  G13 at 74018010')
label(30, 742, 'Enlarged photographic details. The two manuscripts are shown at different scales.', 16)
sheet.save(HERE / 'plate.png')

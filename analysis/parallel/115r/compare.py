"""Reproduce the same-scale comparison from Yale 1006274 with the project crop tool."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'dictionary/10-review'))
from show_ink import original

# Same dimensions. Margins outside the crops carry all labels.
windows = [
    ('1', 1478, 217, 'Ink 131038'),
    ('40', 1695, 2783, 'High return'),
    ('9', 347, 688, 'Low bowl'),
    ('8', 574, 631, 'One free slant'),
]
width, height, zoom = 178, 86, 3
w, h = width * zoom, height * zoom
sheet = Image.new('RGB', (2*w+48, 2*h+126), '#fcfbf6')
draw = ImageDraw.Draw(sheet)
for i, (line, x, y, label) in enumerate(windows):
    a, b = 16+(i%2)*(w+16), 47+(i//2)*(h+60)
    draw.text((a,b-31), f'Line {line}   ·   {label}', font=ImageFont.truetype('DejaVuSans.ttf',20), fill='#203f36')
    im = original(203).crop((x, y, x+width, y+height))
    sheet.paste(im.resize((w,h)), (a,b))
sheet.save(HERE / 'comparison.png')

# Compare the complete surrounds of the crossing. Three crops are upright.
# The radial writing on 67v is rotated around the centre of its local window.
ray = original(122).crop((3350,2170,3645,2580)).rotate(
    104, resample=Image.Resampling.BICUBIC, expand=True)
runs = [
    ('115r   ·   Ink 131222', original(203), 962, 331),
    ('102v   ·   Run 18200305', original(182), 1457, 1435),
    ('17r   ·   Run 3300803', original(33), 744, 947),
    ('67v   ·   Run 12202703, turned 104°', ray, 90, 138),
]
sheet = Image.new('RGB', (1248, 586), '#fcfbf6')
draw = ImageDraw.Draw(sheet)
for i, (label, image, x, y) in enumerate(runs):
    a, b = 16+(i%2)*616, 47+(i//2)*288
    draw.text((a,b-31), label, font=ImageFont.truetype('DejaVuSans.ttf',20), fill='#203f36')
    sheet.paste(image.crop((x,y,x+300,y+115)).resize((600,230)),(a,b))
sheet.save(HERE / 'crossing.png')

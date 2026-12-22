"""Rebuild the reading plates and recount lines from the current visual book."""
import csv
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
STARTS = {
    184: {1, 5, 9, 12, 14, 17, 20, 21, 27, 30, 33, 37, 39, 43},
    185: {1, 5, 10, 12, 16, 19, 22, 27, 30, 34, 36, 39, 43},
}
with (ROOT / 'index.csv').open() as source:
    images = {int(r['order']): Image.open(ROOT / r['file'])
              for r in csv.DictReader(source) if int(r['order']) in STARTS}
lines = defaultdict(list)
with (ROOT / 'analysis/dictionary/10-review/visual/symbols/current/locations.tsv').open() as source:
    for r in csv.DictReader(source, delimiter='\t'):
        page, line = int(r['scan']), int(r['segment'])
        if page in STARTS and 1 <= line <= {184: 46, 185: 45}[page]:
            lines[page, line].append(r)

for page, starts in STARTS.items():
    text = {n: rows for (p, n), rows in lines.items() if p == page}
    rows = [r for line in text.values() for r in line if r['code'] == 'G7']
    hits = {int(r['segment']) for r in rows}
    initial = {n for n in text if text[n][0]['code'] == 'G7'}
    print(page, 'opening lines', sorted(starts & hits), 'other lines', sorted(hits - starts),
          'initial', sorted(starts & initial), 'short', [n for n in text
          if int(text[n][-1]['box'].split()[2]) < 2200])
    plate = Image.new('RGB', (1200, 166 * ((len(rows)+3)//4)), '#eee')
    draw = ImageDraw.Draw(plate)
    for k, r in enumerate(rows):
        x, y, u, v = map(int, r['box'].split())
        a, b = (x+u)//2, (y+v)//2
        i, j = 300*(k%4), 166*(k//4)
        plate.paste(images[page].crop((a-148, b-71, a+148, b+71)), (i, j))
        draw.text((i+4, j+144), r['ink']+'  '+r['variant']+'   '+r['box'], fill='black')
    plate.save(OUT / f'returns{page}.jpg', quality=96)

plate = Image.new('RGB', (812, 7*144), '#eee')
draw = ImageDraw.Draw(plate)
for col, samples in enumerate(([(184, n) for n in (2, 6, 7, 13, 16, 19, 28)],
                               [(185, 3), (185, 14), (185, 24), (185, 45), (184, 34), (184, 41)])):
    for k, (page, n) in enumerate(samples):
        r = lines[page, n][0]
        x, y, _, _ = map(int, r['box'].split())
        i, j = 406*col, 144*k
        plate.paste(images[page].crop((x-52, y-37, x+348, y+78)), (i, j))
        draw.text((i+4, j+117), r['ink']+f'   {x}, {y}', fill='black')
plate.save(OUT / 'small.jpg', quality=97)

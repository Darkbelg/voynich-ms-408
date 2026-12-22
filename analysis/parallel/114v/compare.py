"""Reproduce the opening row and five unresolved details from Yale 1006273."""
import csv
import json
import sys
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PHOTO = HERE.parents[2] / 'images/202_114v_1006273.tif'
# Original colour windows, 192 × 128 px, all at the same scale.
windows = [
    (662, 230, '202001008', 'G63'),
    (1037, 197, '202001018 + 019', 'G63'),
    (1181, 174, '202001020 · 023 · 024', 'G7   ?   [G75]'),
    (1384, 200, '202001025 · 028', '[G64]   G64'),
    (1840, 174, '202001037 · 039', 'G64   G64'),
    (2114, 171, '202001047', 'G63'),
]


def vips(*args):
    run(['vips', *map(str,args)], check=True)


with TemporaryDirectory() as tmp:
    base = Path(tmp)
    panels = []
    for i, (x, y, label, reading) in enumerate(windows):
        vips('crop', PHOTO, base/'crop.v', x, y, 192, 128)
        vips('resize', base/'crop.v', base/'zoom.v', 3)
        caption = base/'caption.svg'
        caption.write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="576" height="48">
<rect width="100%" height="100%" fill="#f7f5ef"/>
<g font-family="DejaVu Sans" fill="#203f36" font-size="21">
<text x="12" y="32">{label}</text>
<text x="564" y="32" font-weight="bold" text-anchor="end">{reading}</text></g></svg>''')
        vips('flatten', caption, base/'label.v')
        dst = base/f'panel{i}.v'
        vips('join', base/'label.v', base/'zoom.v', dst, 'vertical')
        panels.append(dst)
    vips('arrayjoin', ' '.join(map(str, panels)), HERE/'outlines.png', '--across', 2,
         '--shim', 12, '--background', '247 245 239')

# Compare the five remaining question marks at a common scale. The orange
# rule spans the indexed width and stays outside the photograph.
sys.path.insert(0, str(HERE.parents[1] / 'dictionary/10-review/visual/reader-guide'))
from plates import sheet

by_id = {r[0]:r[5:9] for r in json.loads((HERE.parent/'data/202.js').read_text().split(',',1)[1][:-3])}
with (HERE/'decisions.tsv').open() as f:
    ids = [int(r['ink']) for r in csv.DictReader(f, delimiter='\t') if r['reading']=='?']
targets = [dict(code='?', ink=i, scan=202, left=l, top=t, right=r, bottom=b)
           for i in ids for l,t,r,b in [by_id[i]]]
sheet(targets, HERE/'open.png', across=5, width=220, height=198, zoom=2.2)

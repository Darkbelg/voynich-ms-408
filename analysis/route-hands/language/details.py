"""Edition-guided examples, not blind material. Run after windows.py."""
from PIL import Image
from pathlib import Path
import csv
base=Path(__file__).resolve().parent
with (base/'windows.csv').open() as f:
    files={r['view']:r['file_from_project'] for r in csv.DictReader(f)}
items=[
    ('U','103r-4', (285,305,1720,500)),
    ('V','104v-4', (395,280,2515,497)),
    ('W','105r-26', (165,1830,2520,2480)),
    ('X','106v-45', (276,2780,2525,3370)),
    ('D','92a-start', (28,43,715,348)),
]
with (base/'details.csv').open('w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['view','file_from_project','x0','y0','x1_exclusive','y1_exclusive'])
    for key,name,box in items:
        with Image.open(base.parents[2]/files[key]) as im:
            im.crop(box).save(base/'windows'/(name+'.png'))
        out.writerow([name,files[key],*box])

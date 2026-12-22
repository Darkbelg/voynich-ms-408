"""Reproduce views of the left panel of Yale colour TIFF 1006199."""
import csv
from pathlib import Path
from hashlib import sha256
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
# Views in original left panel coordinates
VIEWS = {
    'west': (650,1410,2040,2630,1),
    'east': (1490,530,2830,1780,1),
    'west-detail': (1070,1780,1660,2280,2),
    'east-detail': (1910,930,2390,1380,3),
    'hub': (1520,1400,2250,2060,2),
    'w2-end': (1454,2015,1572,2115,9),
    'e-end': (2024,1085,2210,1270,5),
    'ring': (1050,900,2720,2590,1),
}
# Approximate centre, counterclockwise rotation that brings writing upright
LABELS = {
    'w0':(1280,1846,-10), 'w1':(1280,1990,-24), 'w2':(1470,2080,-33),
    'w3':(1508,2230,-47), 'e0':(1964,1145,86), 'e1':(2082,1085,103),
    'e2':(2200,1186,117), 'e3':(2360,1230,126),
}
with (ROOT/'index.csv').open() as source:
    row=next(r for r in csv.DictReader(source) if r['order']=='126')
src=ROOT/row['file']
assert sha256(src.read_bytes()).hexdigest()==row['sha256']
with Image.open(src) as img:
    panel=img.crop((0,0,2900,3876))
    panel.resize((1450,1938),Image.Resampling.LANCZOS).save(HERE/'panel.png')
    for name,(x0,y0,x1,y1,k) in VIEWS.items():
        window=panel.crop((x0,y0,x1,y1))
        window.resize((window.width*k,window.height*k),Image.Resampling.NEAREST).save(HERE/f'{name}.png')
    for name,(x,y,angle) in LABELS.items():
        area=panel.crop((x-210,y-210,x+210,y+210))
        flat=area.rotate(angle,resample=Image.Resampling.BICUBIC)
        flat.crop((66,148,354,272)).resize((1152,496), Image.Resampling.NEAREST).save(HERE/f'{name}.png')
with (HERE/'source.tsv').open('w') as f:
    record = dict(institution='Yale University Library',**row,first_retrieval='unknown, existing copy')
    writer=csv.DictWriter(f, fieldnames=record.keys(),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerow(record)

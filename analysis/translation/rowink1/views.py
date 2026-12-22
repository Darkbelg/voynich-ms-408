"""Generate views from the unmodified ordinary Yale colour scan. No transcriptions."""
from pathlib import Path
import csv
from hashlib import sha256
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
with (ROOT / 'index.csv').open() as f:
    record = next(r for r in csv.DictReader(f) if r['order']=='176')
src = ROOT / record['file']
assert sha256(src.read_bytes()).hexdigest()==record['sha256']
crops = {
    'context': (760,1550,2750,2470,1),
    'right': (2190,1560,2750,1790,3),
    'text': (2180,2240,2740,2490,3),
    'left': (790,1580,1300,1810,3),
    'middle': (1580,2120,2140,2380,3),
    'left_tip': (951,1655,1090,1770,8),
    'middle_tip': (1818,2245,2120,2360,5),
    'right_tip': (2480,1638,2670,1770,7),
    'text_tip': (2393,2350,2610,2470,6),
    'preceding': (2050,2260,2420,2450,4),
    'left_wide': (640,1600,1550,1810,2),
    'middle_wide': (1540,2180,2580,2370,2),
}
with Image.open(src) as img:
    img.resize((1401,1848),Image.Resampling.LANCZOS).save(HERE/'page.jpg',quality=93)
    for name,(x0,y0,x1,y1,k) in crops.items():
        window=img.crop((x0,y0,x1,y1))
        window.resize(((x1-x0)*k,(y1-y0)*k),Image.Resampling.NEAREST).save(HERE/(name+'.png'))

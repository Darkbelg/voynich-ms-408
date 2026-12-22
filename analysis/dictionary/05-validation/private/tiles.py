from pathlib import Path
from PIL import Image
import csv
base=Path(__file__).resolve().parent
root=base.parents[3]
ids={r['scan'] for r in csv.DictReader(open(base.parents[1]/'coordination/reserve.csv'))}
for r in csv.DictReader(open(root/'index.csv')):
    s=r['order']
    if s not in ids: continue
    d=base/'tiles'/s
    d.mkdir(exist_ok=True,parents=True)
    im=Image.open(root/r['file'])
    w,h=im.size
    assert (w,h)==(int(r['width']),int(r['height']))
    im.resize((w//4,h//4)).save(d/'overview.jpg',quality=93)
    for x in range(0,w-100,1500):
        for y in range(0,h-100,2000):
            a,b=min(w,x+1650),min(h,y+2150)
            im.crop((x,y,a,b)).resize(((a-x+1)//2,(b-y+1)//2)).save(d/f'{x}_{y}_{a}_{b}.png')

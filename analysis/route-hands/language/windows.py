"""Lossless windows for visual checks. Paths relative to this directory."""
from pathlib import Path
import csv
from PIL import Image

base = Path(__file__).resolve().parent
here = base / "windows"
here.mkdir(exist_ok=True)
root = base.parents[2]
with (root/'index.csv').open() as f:
    files = {row['yale_label']: root/row['file'] for row in csv.DictReader(f)}
michael = base.parent/'sources/michael/images'
with (base/'windows.csv').open('w') as f:
    w = csv.writer(f)
    w.writerow(['view','file_from_project','x0','y0','x1_exclusive','y1_exclusive'])
    def save(name,path,box):
        with Image.open(path) as im:
            assert box[2] <= im.width and box[3] <= im.height
            im.crop(box).save(here/(name+'.png'))
        w.writerow([name,path.relative_to(root),*box])
    for name,folio in zip('UVWX',('103r','104v','105r','106v')):
        path = files[folio]
        with Image.open(path) as im:
            save(name,path,(0,0,im.width,605))
    for name,page in zip('ABCDEFGH',['090_2b','091_2a','091_2b','092a','092b','093a','093b','131b']):
        save(name,michael/(page+'_o.jpg'),(0,0,780,1093))
    # Context for the second look. Follow the original label selection and keep neighbours visible.
    with (base.parent/'labels.csv').open() as key:
        for r in csv.DictReader(key):
            x0,y0,x1,y1 = (int(r[k]) for k in ('x0','y0','x1','y1'))
            x=(x0+x1)//2
            y=(y0+y1)//2
            save('card'+r['card'],root/r['file'],(x-460,y-500,x+460,y+320))
    for month in range(1,13):
        save(f'N{month:02}',base.parent/f'north/sap/W262_{2*month+3:06}_sap.jpg',(340,280,860,380))
    save('headed',michael/'131b_o.jpg',(70,65,674,110))

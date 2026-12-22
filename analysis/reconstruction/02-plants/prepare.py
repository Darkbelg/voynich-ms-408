from pathlib import Path
import csv,hashlib
from PIL import Image
root=Path('../../..')
def rows(p):
    with open(p) as f:return list(csv.DictReader(f))
dev={int(r['scan']) for r in rows('../10-checks/split.csv') if 61<=int(r['scan'])<=104 and r['split']=='development'}
panels=[r for r in rows(root/'inventory/panels.csv') if int(r['scan']) in dev]
for row in panels:row.pop('view_note')
idx=[r for r in rows(root/'index.csv') if int(r['order']) in dev]
for f,data in [('panels.csv',panels),('sources.csv',idx)]:
    with open(f,'w') as stream:
        w=csv.DictWriter(stream,fieldnames=data[0].keys());w.writeheader();w.writerows(data)
for r in idx:
    p=root/r['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    with Image.open(p) as im:
        im.thumbnail((840,1200))
        im.save('context/%03d.jpg'%int(r['order']),quality=92)

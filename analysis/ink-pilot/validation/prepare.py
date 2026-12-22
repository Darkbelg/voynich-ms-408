from pathlib import Path
import hashlib,csv
from PIL import Image
for r in csv.DictReader(open('../reserve.csv')):
    f=Path('..') / r['source']
    assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
    i=Image.open(f)
    base='inputs/'+r['id']
    page=i.copy()
    page.thumbnail((500,600))
    page.save(base+'.jpg',quality=90)
    if Path('windows.csv').exists():
        row=next(x for x in csv.DictReader(open('windows.csv')) if x['id']==r['id'])
        i.crop(tuple(int(row[k]) for k in ('cx','cy','right','bottom'))).save(base+'.png')

import csv,json
from pathlib import Path
from PIL import Image
base=Path(__file__).parent
def read(name):return list(csv.DictReader((base/name).open()))
regs={a['id']:a for a in read('regions.csv')}
with (base/'queries04.jsonl').open('x') as out:
    for s in read('selection.csv'):
        r=regs[s['id']]
        assert r['state']=='inspected' and r['ccw'] and r['image_id']==s['image_id']
        path=Path(r['view']).relative_to('private')
        w,h=Image.open(base/path).size
        o=int(r['overlap'] or 0)
        print(json.dumps(dict(id=s['id'],scan=int(s['scan']),source=str(path),box=[o,0,w-o,h],angles=[0])),file=out)

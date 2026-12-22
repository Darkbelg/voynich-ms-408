from pathlib import Path
import csv, hashlib, datetime
from PIL import Image
here=Path(__file__).resolve().parent
root=here.parents[2]
def records(p):
    with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
split={int(r['scan']):r['split'] for r in records(here.parent/'10-checks/split.csv') if 105<=int(r['scan'])<=134}
dev={s for s in split if split[s]=='development'}
assert dev==set(range(105,135))-set(range(109,113))
index={int(r['order']):r for r in records(root/'index.csv') if int(r['order']) in dev}
panels={s:[p for p in records(here/'navigation.csv') if int(p['scan'])==s] for s in index}
assign={}
for i,(a,b) in enumerate([(105,110),(111,116),(117,122),(123,126),(127,134)]):
    scans=[s for s in range(a,b+1) if s in dev]
    for j in (0,1):assign[f'{2*i+1+j:02}']=scans[::-1] if j else scans
if __name__=='__main__':
    with (here/'sources.csv').open('w',newline='') as f,(here/'sources.md').open('w') as md:
        w=csv.writer(f)
        w.writerow(['scan','label','panels','image_id','width','height','provider','local','url','retrieval_date','local_created','accessed','sha256'])
        print('# Original images\n\nYale University Library, Beinecke MS 408. [Catalogue](https://collections.library.yale.edu/catalog/2002046) · [Local index](../../../index.csv) · [Navigation](navigation.csv) · [Dates, IDs and verified SHA-256](sources.csv). Retrieval dates were not recorded in the index. Local creation dates are filesystem evidence only. No new downloads.\n\nScan | Panels | Local original | Yale TIFF | Context\n---|---|---|---|---',file=md)
        for s,r in index.items():
            src=root/r['file']
            created=datetime.date.fromtimestamp(src.stat().st_birthtime)
            digest=hashlib.sha256(src.read_bytes()).hexdigest()
            assert digest==r['sha256']
            names=' '.join(p['panel'] for p in panels[s])
            path='../../../'+r['file']
            url=r['yale_original_url']
            w.writerow([s,r['yale_label'],names,r['image_id'],r['width'],r['height'],'Yale University Library',path,url,'unknown',created,'2026-12-17',digest])
            with Image.open(src) as im:
                assert im.size==(int(r['width']),int(r['height']))
                im.thumbnail((im.width//10,im.height//10))
                im.save(here/f'lead/context/{s}.jpg',quality=90)
            print(f"{s} | {names} | [{r['image_id']}]({path}) | [Yale]({url}) | [Overview](lead/context/{s}.jpg)",file=md)
    print(len(index),sum(map(len,panels.values())))

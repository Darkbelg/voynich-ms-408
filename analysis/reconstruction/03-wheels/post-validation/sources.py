from pathlib import Path
import csv, hashlib
from PIL import Image
root=Path('../../../..')
def read(p):
    with open(p, encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t' if str(p).endswith('.tsv') else ','))
def write(p,header,rows):
    with open(p,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t' if str(p).endswith('.tsv') else ',',lineterminator='\n')
        w.writerow(header.split() if isinstance(header,str) else header)
        w.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
if __name__=='__main__':
    coord=Path('../../coordination')
    pair=[r for r in read(coord/'post-validation-pairs.csv') if r['team']=='03']
    ids={int(r[k]) for r in pair for k in ('first','second')}
    assert ids=={109,110,111,112}
    panels=[r for r in read(coord/'post-validation-navigation.csv') if int(r['scan']) in ids]
    assert len(panels)==4
    for name,rows in [('pairs',pair),('navigation',panels)]:write(name+'.csv',list(rows[0]),[list(r.values()) for r in rows])
    rows=[]
    for r in read(root/'index.csv'):
        if int(r['order']) not in ids:continue
        p=root/r['file']
        assert sha(p)==r['sha256'] and p.stat().st_size==int(r['bytes'])
        with Image.open(p) as im:
            assert im.size==(int(r['width']),int(r['height']))
            im.thumbnail((680,870))
            im.save('lead/'+r['order']+'.jpg',quality=92)
        rows.append([*r.values(),str(p),'Yale University Library, Beinecke MS 408','unrecorded','2026-12-17'])
    assert len(rows)==4
    write('sources.csv',[*read(root/'index.csv')[0],'local','institution','retrieved','verified'],rows)
    print('Verified',len(rows),'indexed originals')

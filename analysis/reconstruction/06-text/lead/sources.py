from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw
base=Path('../../..')
def rows(p):
    with open(p) as f:return list(csv.DictReader(f))
split={int(r['scan']):r['split'] for r in rows('../10-checks/split.csv') if 183<=int(r['scan'])<=213}
ok=[s for s in split if split[s]=='development']
assert ok==[183,184,185,186,*range(191,214)]
index={int(r['order']):r for r in rows(base/'index.csv') if int(r['order']) in ok}
panels=rows(base/'inventory/panels.csv')
def original(s):
    assert s in ok
    return base/index[s]['file']
if __name__=='__main__':
    with open('sources.csv','w') as f:
        out=csv.writer(f)
        out.writerow(['scan','label','panels','image_id','width','height','source','local_from_06','original_url','sha256','local_access','original_download','version'])
        for i,s in enumerate(ok):
            r=index[s]
            p=original(s)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
            a=Image.open(p)
            assert a.size==(int(r['width']),int(r['height']))
            out.writerow([s,r['yale_label'],'|'.join(t['panel'] for t in panels if int(t['scan'])==s),r['image_id'],*a.size,'Yale University Library, Beinecke MS 408',p,r['yale_original_url'],r['sha256'],'2026-12-17','unrecorded in index','TIFF as indexed'])
            if i%4==0:sheet=Image.new('RGB',(2000,780),'white')
            a.thumbnail((500,750))
            sheet.paste(a,(i%4*500,25))
            ImageDraw.Draw(sheet).text((i%4*500+15,2),str(s),fill='black',font_size=20)
            if i%4==3 or s==213:sheet.save('lead/context-%s.jpg'%(i//4),quality=94)

"""Make offline reference views from unaltered ordinary colour scans."""
import csv, subprocess, hashlib
from pathlib import Path
here = Path(__file__).resolve().parent
dest = here/'views'
dest.mkdir(exist_ok=True)
src = {int(r['order']):r for r in csv.DictReader((here.parent/'grounding/sources.tsv').open(),delimiter='\t')}
def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
views = []
seen = set()
def view(n, name, x=None, y=None, w=None, h=None):
    info = src[n]
    source = here.parent/'grounding'/info['file']
    if n not in seen:
        assert digest(source)==info['sha256']
        seen.add(n)
    if x is None:
        target = dest/(name+'.jpg')
        x,y,w,h = 0,0,int(info['width']),int(info['height'])
        subprocess.run(['vips','thumbnail',source,str(target)+'[Q=87,strip]',str(1700 if w>h else 760)],check=True)
    else:
        target = dest/(name+'.png')
        subprocess.run(['vips','crop',source,target,*map(str,(x,y,w,h))],check=True)
    views.append(dict(view='views/'+target.name,scan=n,folio=info['yale_label'],x=x,y=y,width=w,height=h,
                      sha256=digest(target),local=info['file'],original=info['yale_original_url'],
                      institution=info['institution'],retrieved=info['retrieved'],source_sha256=info['sha256']))
for n in [175,176,153,140,130,203,162]:
    view(n,str(n))
view(162,'three-lines',675,1700,1955,530)
view(162,'between',6180,1820,1040,630)
view(199,'star',20,581,1220,496)
view(180,'v38',2820,1740,2290,1850)
for start,x,y in [(162006008,1153,1917),(162006025,1893,1906),(162007014,1473,1985),
                  (162007034,2303,1974),(162008007,1122,2056),(162008037,2410,2039)]:
    view(162,str(start),x-150,y-100,310,165)
with (here/'views.tsv').open('w',newline='') as f:
    tab=csv.DictWriter(f, fieldnames=views[0],delimiter='\t',lineterminator='\n')
    tab.writeheader()
    tab.writerows(views)

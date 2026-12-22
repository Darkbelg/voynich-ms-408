"""Locate native windows separately from short observations. All paths relative to release."""
from sources import *
from PIL import ImageChops
from collections import Counter
import re
sources={p['order']:p for p in read('sources.csv')}
panels=read('pairs.csv')
rows=[]
for s,src in sources.items():
    orig=Image.open(src['local']).convert('RGB')
    w,h=orig.size
    assigned=[p['reader'] for p in panels if s in [p['first'],p['second']]]
    for reader in assigned:
        for path in sorted(Path(reader).glob(s+'*.png')):
            numbers=list(map(int,re.findall('[0-9]+',path.stem)))
            if len(numbers)==1:continue
            im=Image.open(path).convert('RGB')
            x,y=numbers[1:3]
            box=x,y,x+im.width,y+im.height
            if reader=='04':
                assert tuple(numbers[3:])==im.size,(path,box)
            else:
                assert len(numbers)==3 or tuple(numbers[1:])==box,(path,box)
            assert ImageChops.difference(orig.crop(box),im).getbbox() is None,path
            rows.append([s,reader,*box,str(path),'exact PNG'])
    for p in read('windows.csv')+read('lead/checks.csv')+read('lead/bands.csv'):
        if p['scan']!=s:continue
        box=tuple(int(p[k]) for k in ('x0','y0','x1','y1'))
        im=Image.open(p['crop']).convert('RGB')
        assert ImageChops.difference(orig.crop(box),im).getbbox() is None,p
        rows.append([s,'lead',*box,p['crop'],'exact PNG'])
write('crops.csv','scan reader x0 y0 x1 y1 file check',rows)
all_regions=[]
for s,src in sources.items():
    w,h=int(src['width']),int(src['height'])
    rec=[p for p in rows if p[0]==s]
    ys=sorted({0,h,*(r[k] for r in rec for k in (3,5))})
    for y,v in zip(ys,ys[1:]):
        sub=[r for r in rec if r[3]<=y<r[5]]
        xs=sorted({0,w,*(r[k] for r in sub for k in (2,4))})
        for x,u in zip(xs,xs[1:]):
            who=' '.join(sorted(set(r[1] for r in sub if r[2]<=x<r[4]))) or '-'
            all_regions.append([s,x,y,u,v,who])
    assert sum((u-x)*(v-y) for t,x,y,u,v,n in all_regions if s==t)==w*h
write('native-areas.tsv','scan x0 y0 x1 y1 native_windows_by',all_regions)
print(Counter((s,r) for s,r,*_ in rows))

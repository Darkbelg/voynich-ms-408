"""Find an offline viewing crop per row. Uses geometry only, not inferred readings."""
from pathlib import Path
from collections import defaultdict, Counter
import csv
from view import src,root,Image
files=defaultdict(list)
Path('supplement').mkdir(exist_ok=True)
for f in sorted(Path('.').glob('*/*.png')):
    if f.parent.name=='supplement':continue
    s,*b=map(int,f.stem.split('_'))
    assert s in src
    files[f.parent.name,s].append((f,b))
counts=Counter()
with open('spans.tsv',encoding='utf-8') as f,open('locations.tsv','w',encoding='utf-8') as out:
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow('export_row scan panel reader line order source context native_crop box_extent supplemental_full_crop'.split())
    for i,r in enumerate(csv.DictReader(f,delimiter='\t'),2):
        s=int(r['scan']);d=r['reader'];p=r['panel']
        x,y,X,Y=[int(r[k]) for k in ('x0','y0','x1','y1')]
        def score(t):
            a,b,c,e=t[1]
            return max(0,min(X,c)-max(x,a))*max(0,min(Y,e)-max(y,b)),-(c-a)*(e-b)
        best=max(files[d,s],key=score)
        extent='inside' if score(best)[0]==(X-x)*(Y-y) else 'partial'
        counts[extent]+=1
        extra=''
        if extent=='partial':
            with Image.open(root/src[s]['file']) as im:
                b=(max(0,x-260),max(0,y-180),min(im.width,X+260),min(im.height,Y+180))
                extra=Path('supplement')/('_'.join(map(str,[s,*b]))+'.png')
                im.crop(b).save(extra)
        w.writerow([i,s,p,d,r['line'],r['order'],'../../../'+src[s]['file'],f'context/{s}_{p}.jpg',best[0],extent,extra])
print(counts)

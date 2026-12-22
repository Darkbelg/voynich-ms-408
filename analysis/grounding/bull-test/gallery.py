from windows import *
from concurrent.futures import ThreadPoolExecutor
import json
ranges=[(3,113,'Early plant pages'),(114,120,'f57v to f66v'),(121,126,'Sky diagrams'),(127,134,'Zodiac'),(135,154,'Figures and bathing'),(155,158,'f85 and f86 foldout'),(159,182,'Plants and vessels'),(183,206,'Final text pages')]
sources={r['order']:r for r in rows('../sources.tsv')}
main=[r for r in rows('hits.tsv') if r['whole']=='1' and r['key'] in ('A','B')]
dest=HERE/'groups'
dest.mkdir(exist_ok=True)
def section(s):
    return next(i for i,(l,h,name) in enumerate(ranges) if l<=int(s)<=h)
def crop(r):
    n=int(r['scan'])
    x,y,X,Y=map(int,r['boxes'].split())
    sourceinfo=sources[r['scan']]
    d=int(r['angle'])
    w,h=330,156
    ox=max(w//2,min((x+X)//2,int(sourceinfo['width'])-w//2))
    oy=max(h//2,min((y+Y)//2,int(sourceinfo['height'])-h//2))
    if d:
        assert 205<ox<int(sourceinfo['width'])-205 and 205<oy<int(sourceinfo['height'])-205, r['run']
    path=dest/(r['run']+'.jpg')
    if not path.exists():window(str(path)+'[Q=93]',n,ox,oy,d,w,h)
    return dict(n=n,folio='f'+sourceinfo['yale_label'].split(' (part)')[0],id=r['run'],ink=r['ink'],key=r['key'],section=section(n),gaps=r['gaps'],x=ox,y=oy,angle=d)
with ThreadPoolExecutor(max_workers=3) as pool:
    g=list(pool.map(crop,main))
inv=[r for r in rows('inventory.tsv') if '?' not in r['signs'] and not r['flags'] and '1' not in r['tentative']]
counts=[]
for i,(l,h,label) in enumerate(ranges):
    def filterby(k):
        return [r for r in g if r['key']==k and r['section']==i]
    local=[r for r in inv if l<=int(r['scan'])<=h]
    counts.append(dict(section=label,scans=f'{l}–{h}',eligible=len(local),first=len(filterby('A')),second=len(filterby('B')),both=len({r['n'] for r in filterby('A')}&{r['n'] for r in filterby('B')})))
save('areas.tsv',counts)
save('groups.tsv',g)
(HERE/'data.js').write_text('const records='+json.dumps(g,ensure_ascii=False)+';\nconst sections='+json.dumps(counts,ensure_ascii=False)+';\n')
print(len(g))

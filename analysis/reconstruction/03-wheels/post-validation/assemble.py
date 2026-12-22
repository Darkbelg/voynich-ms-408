"""Index the filed observations. Run inside post-validation with python3 -B."""
from sources import *
from collections import defaultdict, Counter
import numpy as np
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
def box(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
def envelope(rs):
    x,y,u,v=zip(*(box(r) for r in rs))
    return min(x),min(y),max(u),max(v)
def key(r):return [r[k] for k in header[:5]]
records=defaultdict(list)
routes=defaultdict(list)
panels={p['scan']:p for p in read('navigation.csv')}
sources={p['order']:p for p in read('sources.csv')}
raw=[]
ledger=[]
for assignment in read('pairs.csv'):
    reader=assignment['reader']
    for pos,s in enumerate((assignment['first'],assignment['second']),1):
        p=panels[s]
        base=f'{reader}/{s}'
        data=read(base+'.tsv')
        assert data and Path(base+'.md').stat().st_size>0
        for r in data:
            assert list(r)==header and None not in r.values() and r['observed'].strip() and r['line'].strip() and r['status'].strip(),r
            assert key(r)[:3]==[s,p['panel'],reader],r
            x,y,u,v=box(r)
            assert 0<=x<u<=int(p['right']) and 0<=y<v<=int(p['bottom']),r
            seq=routes[tuple(key(r)[:4])]
            assert int(r['order'])==len(seq)+1,r
            seq.append(r)
            raw.append(list(r.values()))
            records[s,reader].append(r)
        ledger.append([reader,'r'+reader,'low','resumed','inherited',s,p['panel'],pos,len(data),len(set(r['line'] for r in data)),sum(bool(r['gap_px']) for r in data),base+'.md',base+'.tsv','filed'])
write('ledger.csv','reader role effort context model scan panel position spans runs numeric_gaps notes raw status',ledger)
write('spans.tsv',header,raw)
gaps=[]
runs=[]
for k,rs in routes.items():
    runs.append([*k,len(rs),*envelope(rs),*box(rs[0]),*box(rs[-1])])
    for i,r in enumerate(rs):
        if not r['gap_px']:continue
        n=int(r['gap_px'])
        x,y,u,v=box(r)
        dx=['']*4
        if i+1<len(rs):
            a,b,c,d=box(rs[i+1])
            dx=[a-u,x-c,b-v,y-d]
        axes=' '.join(k for k,t in zip(('+x','-x','+y','-y'),dx) if t==n)
        gaps.append([*key(r),n,*dx,axes or 'see notes'])
write('runs.tsv','scan panel reader line spans x0 y0 x1 y1 first_x0 first_y0 first_x1 first_y1 last_x0 last_y0 last_x1 last_y1',runs)
write('gaps.tsv','scan panel reader line order following_px plus_x minus_x plus_y minus_y matching_projections',gaps)
coverage=[]
single=[]
partition=[]
palette=np.array([[0,0,0],[5,164,215],[248,130,10],[25,164,80]],dtype='uint8')
for s,p in panels.items():
    a,b=sorted(r for t,r in records if t==s)
    im=Image.open(sources[s]['local']).convert('RGB')
    w,h=im.size
    assert (w,h)==(int(p['right']),int(p['bottom'])) and (p['left'],p['top'])==('0','0')
    mask=np.zeros((h,w),dtype='uint8')
    for bit,reader in [(1,a),(2,b)]:
        for r in records[s,reader]:
            x,y,u,v=box(r)
            mask[y:v,x:u]|=bit
    for bit,reader in [(2,a),(1,b)]:
        for r in records[s,reader]:
            x,y,u,v=box(r)
            if not (mask[y:v,x:u]&bit).any():single.append([*key(r),x,y,u,v])
    totals=np.bincount(mask.ravel(),minlength=4).tolist()
    counts=Counter(r[2] for r in single if r[0]==s)
    coverage.append([s,p['panel'],a,b,len(records[s,a]),len(records[s,b]),counts[a],counts[b],*totals, f'{a}/{s}.md',f'{b}/{s}.md',f'lead/map{s}.jpg',f'limits.md#{s}'])
    # Coalesce consecutive scanlines with identical occupied intervals.
    old={}
    for y,row in enumerate(mask):
        ends=[0,*(np.flatnonzero(row[1:]!=row[:-1])+1).tolist(),w]
        now={}
        for x,u in zip(ends,ends[1:]):
            k=(x,u,int(row[x]))
            now[k]=old.pop(k,y)
        for (x,u,m),top in old.items():partition.append([s,x,top,u,y,('-',a,b,'both')[m]])
        old=now
    for (x,u,m),top in old.items():partition.append([s,x,top,u,h,('-',a,b,'both')[m]])
    assert sum((u-x)*(v-y) for t,x,y,u,v,m in partition if t==s)==w*h
    blend=Image.blend(im,Image.fromarray(palette[mask]),.43)
    out=Image.composite(blend,im,Image.fromarray((mask!=0).astype('uint8')*255))
    out.thumbnail((1700,2200))
    out.save(f'lead/map{s}.jpg',quality=94)
write('coverage.csv','scan panel a b spans_a spans_b single_a single_b neither_px2 a_only_px2 b_only_px2 both_px2 notes_a notes_b map limits',coverage)
write('single.tsv','scan panel reader line order x0 y0 x1 y1',single)
write('regions.tsv','scan x0 y0 x1 y1 readers',partition)
print(len(raw),'spans',len(routes),'runs',len(single),'singles',len(gaps),'gap estimates',Counter(r[-1] for r in gaps))

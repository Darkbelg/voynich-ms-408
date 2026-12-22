"""Append the released 32 scans to a new index without rewriting the locked data."""
from collections import Counter, defaultdict
from contextlib import ExitStack
import csv, gzip, shutil, sys
import numpy as np
from PIL import Image
from build_index import (HERE,ONE,TWO,THREE,GRID,measurements,contrast,raw_view,
                         sample,rows,table)
from joins import emit,touches
sys.path.insert(0,str(ONE))
from geometry import to_source

D=HERE/'development'
OUT=HERE/'all'
L=ONE/'all'
E=TWO/'extension'
R=THREE/'all'


def integral(mask):
    return np.pad(mask.cumsum(axis=0,dtype=np.int32).cumsum(axis=1,dtype=np.int32),((1,0),(1,0)))


def affected(loc,r,w,h,regions):
    """Mark actual projected pixel centres in the turned view, including curved strips."""
    if not regions:
        return None
    original=[int(loc[k]) for k in ('x0','y0','x1','y1')]
    bounds=[b for b in regions if touches(b,original)]
    if not bounds:
        return None
    x,y=to_source(loc,np.arange(w)[None,:]+.5+r['u_parent'],np.arange(h)[:,None]+.5)
    mask=np.zeros((h,w),dtype=bool)
    for a,b,c,d in bounds:
        mask|=(x>=a)&(x<c)&(y>=b)&(y<d)
    return integral(mask)


def measure(im,rect,trim):
    u,v,U,V=rect
    assert 0<=u<min(im.width,U) and 0<=v<V<=im.height
    if U<=im.width:
        return sample(im,rect)
    assert trim and U-im.width<=im.width-2*trim
    tile=Image.new('L',(U-u,V-v))
    tile.paste(im.crop((u,v,im.width,V)),(0,0))
    tile.paste(im.crop((2*trim,v,U-im.width+2*trim,V)),(im.width-u,0))
    return sample(tile,[0,0,*tile.size])


def extend():
    src={r['scan']:r for r in rows(E/'sources.jsonl')}
    assert set(src)=={int(r['scan']) for r in table(HERE.parent/'coordination/reserve.csv')}
    ledger={r['parent_id']:r for r in rows(E/'regions.jsonl')}
    locs={r['id']:r for r in table(L/'regions.csv')}
    warnings={r['id'] for r in rows(E/'trace-warnings.jsonl')}
    site_warnings={r['site_id'] for r in rows(E/'site-warnings.jsonl')}
    hidden=defaultdict(list)
    for r in rows(E/'visibility.jsonl'):
        if r['state']=='obscured':
            hidden[r['scan']].append(r['box'])
    cells=defaultdict(list)
    with gzip.open(E/'traces.tsv.gz','rt') as f:
        for t in csv.reader(f,delimiter='\t'):
            if t[0]!='id':
                cells[t[4]].append(t[:15])
    stats=defaultdict(Counter)
    padding=defaultdict(Counter)
    OUT.mkdir()
    with ExitStack() as stack:
        def append(name):
            shutil.copyfile(D/name,OUT/name)
            return stack.enter_context((OUT/name).open('ab' if name=='grid.u8' else 'a'))
        meta=csv.writer(append('catalogue.tsv'),delimiter='\t',lineterminator='\n')
        vectors=append('grid.u8')
        margins=append('padding.tsv')
        coverage=append('coverage.jsonl')
        losses=append('losses.jsonl')
        provenance=stack.enter_context((OUT/'regions.jsonl').open('x'))
        n=vectors.tell()//(GRID**2)

        def put(key,scale,box,rect,ccw,flags,reason,vec):
            nonlocal n
            x,y,X,Y=box
            assert 0<=x<X<=src[scan]['width'] and 0<=y<Y<=src[scan]['height']
            meta.writerow([key,scan,src[scan]['yale_id'],parent,scale,*box,*rect,ccw,','.join(flags),reason,n])
            vectors.write(vec)
            n+=1
            for field in ('total','scale_'+scale,reason or 'available'):
                stats[scan][field]+=1

        for r in rows(R/'relations.jsonl'):
            scan=r['scan']
            if scan not in src:
                continue
            parent=r['parent_ids'][0]
            loc=locs[parent]
            entry=ledger[parent]
            assert loc['image_id']==r['image_id']==entry['yale_id']==src[scan]['yale_id']
            assert (THREE/r['view']).resolve()==(TWO/entry['view']).resolve()
            assert (THREE/r['source']).resolve()==(HERE.parents[2]/src[scan]['source']).resolve()
            assert (entry['offset'],entry['trim'])==(r['u_parent'],r['u_trim'])
            r.update(width=loc['width'],overlap=loc['overlap'])
            emit(provenance,{k:v for k,v in r.items() if k not in ('lines','cross')})
            with Image.open(THREE/r['view']) as original:
                im=contrast(original)
                white=integral(np.asarray(original.convert('L'))==255)
            w,h=im.size
            caution=affected(loc,r,w,h,hidden[scan])
            stats[scan]['views']+=1
            stats[scan]['guides']+=len(r['lines'])
            stats[scan]['outside']+=r['outside']
            for key,scale,box,rect,ccw,flags,reason in measurements(r,cells.pop(parent),im):
                u,v,U,V=rect
                vec=measure(im,rect,r['u_trim'])
                x,y,X,Y=max(u-12,0),max(v-12,0),min(w,U+12),min(h,V+12)
                if key in warnings:
                    flags.append('obscured-envelope')
                if caution is not None and caution[Y,X]-caution[y,X]-caution[Y,x]+caution[y,x]:
                    flags.append('obscured-footprint')
                if U>w:
                    flags.append('wrap')
                if not max(vec):
                    reason='flat'
                elif not reason:
                    if any(s in flags for s in ('occlusion-risk','obscured-envelope','obscured-footprint')):
                        reason='obscured-risk'
                    elif min(U-u,V-v)<10: reason='narrow'
                    elif max(vec)<10: reason='weak'
                    elif ccw=='': reason='unoriented'
                if not reason:
                    count=int(white[Y,X]-white[y,X]-white[Y,x]+white[y,x])
                    if count>=16 or U>w:
                        print(key,count,sep='\t',file=margins)
                        padding[scan][scale]+=1
                put(key,scale,box,rect,ccw,flags,reason,vec)
        assert not cells
        for s in rows(E/'sites.jsonl'):
            scan=s['scan']
            parent=s['parent_id']
            assert s['yale_id']==src[scan]['yale_id']
            with Image.open(HERE.parents[2]/src[scan]['source']) as original:
                im=contrast(raw_view(original,s['box'],s['ccw'] or 0))
            rect=[0,0,*im.size]
            flags=['obscured-envelope'] if s['id'] in site_warnings else []
            put(s['id'],'site',s['box'],rect,s['ccw'] if s['ccw'] is not None else '',
                flags,'site-query',sample(im,rect))
        for scan in sorted(src):
            emit(coverage,dict(scan=scan,image_id=src[scan]['yale_id'],**stats[scan]))
            emit(losses,dict(scan=scan,padding=padding[scan],
                             ranked_pool=stats[scan]['available']-sum(padding[scan].values())))
    print(n,sum(stats.values(),Counter()),sum(padding.values(),Counter()))


if __name__=='__main__':
    extend()

"""Location joins, never an assertion of shared ink or an independent repeat."""
import json
from collections import Counter,defaultdict
from build_index import B,C,HERE,rows
from retrieve import unpack

D=HERE/'development'


def touches(a,b):
    x,y,X,Y=a
    u,v,U,V=b
    return x<U and u<X and y<V and v<Y


def emit(f,r):
    print(json.dumps(r,separators=(',',':')),file=f)


def join():
    sites={r['id']:r for r in rows(B/'sites.jsonl')}
    judgments={r['site_id']:r for r in rows(B/'comparisons.jsonl')}
    close=defaultdict(list)
    for r in rows(B/'observations.jsonl'):
        close[r['site_id']].append(r)
    refs=defaultdict(list)
    for s in sites.values():
        refs[s['scan']].append(s)
    for r in rows(C/'close.jsonl'):
        refs[r['scan']].append(r)
    cross=defaultdict(lambda:defaultdict(list))
    counts=Counter()
    cells=[]
    owner=None
    with (D/'catalogue.tsv').open() as meta,(D/'cells.jsonl').open('x') as out:
        next(meta)
        for line in meta:
            key,scan,im,parent,scale,*tail=line.rstrip('\n').split('\t')
            if scale not in ('cell','1'):
                continue
            if parent!=owner or '-spiral-' in key:
                for c in cells:
                    counts['cells']+=1
                    counts['without_core']+=int(not c['runs'])
                    emit(out,c)
                cells=[]
                owner=parent
            box=list(map(int,tail[:4]))
            for ref in refs[int(scan)]:
                if touches(box,ref['box']):
                    assert im==ref.get('yale_id',ref.get('image_id'))
                    cross[ref['id']][scale].append(key)
            if scale=='cell':
                cells.append(dict(id=key,box=box,runs=[]))
            elif '-spiral-' not in key:
                linked=False
                for c in cells:
                    if touches(c['box'],box):
                        linked=True
                        c['runs'].append(key)
                        counts['pairs']+=1
                counts['core_without_cell']+=int(not linked)
        for c in cells:
            counts['cells']+=1
            counts['without_core']+=int(not c['runs'])
            emit(out,c)
    with (D/'evidence.jsonl').open('x') as out:
        for scan in sorted(refs):
            for r in refs[scan]:
                key=r['id']
                links=cross[key]
                item=dict(id=key,scan=scan,box=r['box'],cells=links['cell'],runs=links['1'])
                if key in sites:
                    assert len(close[key])==2
                    item.update(comparison=judgments[key],observations=close[key])
                    counts['sites_without_core']+=int(not item['runs'])
                    counts['sites_without_cell']+=int(not item['cells'])
                else:
                    item.update(interval=r)
                emit(out,item)
    print(counts)


if __name__=='__main__':
    join()

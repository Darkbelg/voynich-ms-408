"""Reproduce from the current reading book. No visual classifications."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import groupby, product
import sys
OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.progression.prepare import edition as book
from evidence.hidden.predict import valid, table, write, box, gap, HERE
from evidence.flanks.test import split
from evidence.cuprestore.test import full, space

def templates():
    for head, cups, add in product(((1,87),(87,54)), range(7), ((),(64,))):
        yield head+(3,)+(296,)*cups+add+(75,)

def pieces(ps):
    for r in valid(ps):
        for _,seg in groupby(r.sites,key=lambda a:a.seg):
            u=list(seg)
            w=tuple((a.codes[0] if len(a.codes)==1 else a.codes) if a.codes else None for a in u)
            d=[None]+[gap(a,b) for a,b in zip(u,u[1:])]+[None]
            yield r,u,w,d

def frames():
    masks=defaultdict(set)
    for t in templates():
        for j in range(len(t)):
            masks[len(t),j].add((t[:j],t[j+1:]))
    return masks

def label(k):
    return '+'.join(f'G{v}' for v in k) if isinstance(k,tuple) else f'G{k}'

def hist(c):
    return ' '.join(f'{label(k)}={v}' for k,v in c.most_common())

def near(w,d,k):
    if k==0 or k==len(w)-1 or not w[k-1] or not w[k+1]:return None,None
    pair=w[k-1],w[k+1]
    return pair, (pair,space(d[k]),space(d[k+1]))

def collect(ps):
    masks=frames()
    stats=defaultdict(Counter)
    found=[]
    total=Counter()
    for r,u,w,d in pieces(ps):
        f=split(r.s)
        local=[near(w,d,k) for k in range(len(w))]
        for k,y in enumerate(w):
            if y:
                for key in local[k]:
                    if key:stats[key,f][y]+=1
        for i in range(len(w)-3):
            # For each window the two-site beginning can have at most one mismatch.
            if w[i] not in (1,87) and w[i+1] not in (87,54):continue
            for n in range(4,min(11,len(w)-i)+1):
                z=w[i:i+n]
                if z in ALL:total[z]+=1
                for j,y in enumerate(z):
                    sig=z[:j],z[j+1:]
                    if sig not in masks[n,j]:continue
                    k=i+j
                    pair,bins=local[k]
                    keys=[('frame',sig),pair,bins]
                    keys.extend((('frame',sig),v) if v else None for v in (pair,bins))
                    if y:
                        for index in (0,3,4):
                            key=keys[index]
                            if key:stats[key,f][y]+=1
                    found.append((r,u,d,i,n,j,y,keys))
    return stats,found,total

def modes(c):
    return {k for k in c if c[k]==max(c.values())}

def score(c,y):
    pred=modes(c)
    return (y in pred)/len(pred)

def predict(stats,key,f):
    return sum((stats.get((key,t),Counter()) for t in range(1,7) if t!=f),Counter())

def outputs(ps,stats,found):
    openrows=[]
    known={}
    for r,u,d,i,n,j,y,keys in found:
        a=u[i+j]
        f=split(r.s)
        if y:
            if f<0:continue
            old=known.get(a.ink)
            if old and old[4]>=n: continue
            known[a.ink]=r,u,d,i,n,j,y,keys
            continue
        p=ps[r.s-1]
        counts=[predict(stats,key,f) for key in keys]
        item=dict(scan=r.s,folio=p['label'],row=r.n,ink=a.ink,box=box([a]),n=n,slot=j+1,
            first=u[i].ink,last=u[i+n-1].ink,book=' '.join(map(full,u[i:i+n])),
            gaps=' '.join(str(v) if v!=None else '-' for v in d[i:i+n+1]),
            previous=full(u[i+j-1]) if i+j else '',following=full(u[i+j+1]) if i+j+1<len(u) else '',
            frame=hist(counts[0]),neighbors=hist(counts[1]),neighbors_bins=hist(counts[2]),
            both=hist(counts[3]),both_bins=hist(counts[4]),local=str(HERE.parents[2]/p['source']),yale=p['yale'])
        assert Path(item['local']).is_file()
        openrows.append(item)
    write(OUT/'questions.tsv',openrows)
    scores=defaultdict(Counter)
    for r,u,d,i,n,j,y,keys in known.values():
        f=split(r.s)
        c=[predict(stats,key,f) for key in keys]
        slices=['all',f'{n}.{j+1}']
        if n==6:slices.append('sixes')
        for method,b,extended in [('pair',c[1],c[3]),('pair_bins',c[2],c[4]),('frame',c[0],c[0])]:
            if not b or not extended:continue
            for spec in slices+(['strong'] if extended.total()>=20 and max(extended.values())>=0.95*extended.total() else []):
                t=scores['dev' if f else 'reserve',spec,method]
                t['n']+=1
                t['base']+=score(b,y)
                t['extended']+=score(extended,y)
                t['gain']+=score(b,y)<score(extended,y)
                t['loss']+=score(b,y)>score(extended,y)
    write(OUT/'controls.tsv',[dict(split=a,scope=b,model=c,**v) for (a,b,c),v in sorted(scores.items())])
    print(len(openrows),len(set(t['ink'] for t in openrows)),len(known))
ALL=set(templates())
if __name__=='__main__':
    ps=book()
    stats,found,total=collect(ps)
    for t in templates():print(t,total[t])
    outputs(ps,stats,found)

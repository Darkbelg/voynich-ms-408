"""Frame substitution with no editorial spaces in fitting."""
from math import log2
from random import Random
from typing import NamedTuple
import csv
from itertools import groupby
import json
from pathlib import Path
from collections import Counter, defaultdict

BOOK = Path(__file__).resolve().parents[2] / 'readings.js'
RESERVE = {n for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),(167,168),(175,176),(191,192),(199,200)] for n in range(a,b+1)}


def rows(test=False):
    for pg in json.loads(BOOK.read_text().strip().removeprefix('const manuscript=').rstrip(';'))['pages']:
        scan = pg['scan']
        if (scan in RESERVE) != test or scan in (128,132,156,164,165,171,179,181): continue
        for line,kind,runs in pg['lines']:
            if kind != 'line': continue
            for _,frag in groupby(runs,key=lambda r:r[1]):
                codes,inks,boxes,gaps,metadata = [],[],[],[],[]
                for w,seg,bef,aft,join,items in frag:
                    for j,(ink,it) in enumerate(groupby(items,key=lambda m:m[0])):
                        ls=list(it)
                        g=tuple(int(x[1][1:]) for x in ls) if all(x[1]!='?' and not x[4] for x in ls) else None
                        codes.append(g[0] if g and len(g)==1 else g)
                        inks.append(ink)
                        metadata.append(tuple((v[2],v[3],*v[6:]) for v in ls))
                        boxes.append((ls[0][5][0],min(x[5][1] for x in ls),ls[-1][5][2],max(x[5][3] for x in ls)))
                        gaps.append(bef.rstrip('^') if not j else '')
                assert len(inks)==len(set(inks))
                yield tuple(codes),scan,line,inks,boxes,gaps,metadata



class Site(NamedTuple):
    kind: str
    scan: int
    line: int
    left: tuple
    right: tuple
    longer: int
    ink: tuple
    bounds: tuple
    px: tuple
    dots: tuple
    middle: tuple
    variants_parts_aliases: tuple


def sites(held):
    seen = set()
    for s,sc,l,ink,box,gap,meta in rows(held):
        for i in range(2,len(s)-2):
            side = s[i-1]
            if side in (75,54,63,(57,8,9),(57,8,8,9)):
                y = int(s[i]==1)
                if s[i+y]!=87: continue
                j = i+y+2
                kind = 'opening' if s[j-1]==3 else 'other'
            elif side in (3,2,5) and s[i]==296:
                y = int(s[i+1]==296)
                j = i+1+y
                if s[j]!=75 and s[j:j+2]!=(64,75): continue
                kind = 'cups'
            else:
                continue
            if j+2>len(s) or None in s[i-2:j+2]: continue
            key = sc,ink[i],kind
            assert key not in seen
            seen.add(key)
            # Include one more interval on the left. For cups include the interval
            # after G75 if known. No gap or geometry enters the predictors.
            end = j
            if kind=='cups':
                k = j+1+int(s[j]==64)
                end = k if k<len(s) and s[k] else k-1
            px = tuple(box[t][0]-box[t-1][2] for t in range(i-1,end+1))
            window = box[i-2:j+2]
            bounds = tuple(f(b[a] for b in window) for a,f in enumerate((min,min,max,max)))
            yield Site(kind,sc,l,s[i-2:i],s[j:j+2],y,tuple(ink[i-2:j+2]),
                       bounds,px,tuple(gap[i-1:end+1]),s[i:j],tuple(meta[i-2:j+2]))


def fit(train):
    # A small symmetric prior for the pool. Shrink every other model toward
    # the pooled mean with the weight of ten observations.
    def keys(x):
        return x.left[-1], x.right, (x.left[-1],x.right), (x.left,x.right)
    prior = (sum(x.longer for x in train)+1)/(len(train)+2)
    counts = defaultdict(Counter)
    for x in train:
        for i,key in enumerate(keys(x)):
            counts[i,key][x.longer]+=1

    def predict(x):
        out=[prior]
        for i,key in enumerate(keys(x)):
            dist=counts[i,key]
            out.append((dist[1]+10*prior)/(dist.total()+10))
        return out
    return predict


def compare(train,test):
    predict=fit(train)
    scores=list(zip(*(predict(x) for x in test)))
    print('training',len(train),'test',len(test),'long',sum(x.longer for x in test))
    for label,ps in zip(('pool','left','right2','left+right2','both2'),scores):
        hit=sum((p>=.5)==x.longer for x,p in zip(test,ps))
        loss=sum(-log2(p if x.longer else 1-p) for x,p in zip(test,ps))
        print(f'{label:14} {hit}/{len(test)} {loss/len(test):.4f} bits')
    return predict


def match(test,fav,context):
    by=defaultdict(list)
    for x in test: by[x.scan,context(x)].append(x)
    # Hypergeometric draw: choose the positions receiving the observed number
    # of longer forms within the stratum. First m positions are favoured.
    stats=[]
    scan=Counter()
    for (sc,key),xs in by.items():
        m=sum(fav(x) for x in xs)
        n=len(xs)
        if not 0<m<n: continue
        r=sum(x.longer for x in xs)
        a=sum(x.longer for x in xs if fav(x))
        stats.append((m,n,r,a))
        scan[sc]+=a-m*r/n
    rng=Random(408)
    observed=sum(a for m,n,r,a in stats)
    chance=sum(m*r/n for m,n,r,a in stats)
    weight=sum(m*(n-m)/n for m,n,r,a in stats)
    if not weight:
        print('No matches')
        return
    null=0
    varying=[(m,n,r) for m,n,r,a in stats if 0<r<n]
    fix=sum(a for m,n,r,a in stats if r==n)
    for _ in range(4999):
        sim=fix+sum(sum(v<m for v in rng.sample(range(n),r)) for m,n,r in varying)
        null+=sim>=observed
    print('matched',sum(n for _,n,_,_ in stats),'strata',len(stats),'varying',len(varying),
          'weighted rate difference',round((observed-chance)/weight,3),
          'scan +/-/tie',sum(a>0 for a in scan.values()),sum(a<0 for a in scan.values()),
          sum(a==0 for a in scan.values()),'shuffle >=',null,'of 4999')


def report(train,test,name):
    print('\n',name)
    predict=compare(train,test)
    for from_left in [True,False] if name=='cups' else [True]:
        if from_left:
            code=3 if name=='cups' else 75
            fav=lambda x:x.left[-1]==code
            context=(lambda x:x.right[0]) if name=='cups' else (lambda x:x.right)
            print('after',code)
        else:
            fav=lambda x:x.right[0]==75
            context=lambda x:x.left
            print('before 75')
        for d in [0,20] if name!='cups' else [0]:
            sub=[x for x in test if not d or x.px[1]>=d]
            print('min px',d or 'none','long/short',Counter((int(fav(x)),x.longer) for x in sub))
            match(sub,fav,context)
    for y in [0,1]:
        sub=[x for x in test if x.longer==y]
        print('long' if y else 'short',len(sub))
        if name=='cups':
            # k is index of interval AFTER G75.
            def after(x): return 3+y+int(x.right[0]==64)
            end=[x for x in sub if len(x.px)>after(x)]
            print('at least 20 inside',sum(max(x.px[1:after(x)])>=20 for x in sub),
                  'inside trial gap',sum(any(x.dots[1:after(x)]) for x in sub),
                  'at least 20 after',sum(x.px[after(x)]>=20 for x in end),'of',len(end),
                  'trial gap after',sum(bool(x.dots[after(x)]) for x in end))
        else:
            print('>=20 by cut', [sum(d>=20 for d in z) for z in zip(*(x.px for x in sub))],
                  'trial gap', [sum(bool(d) for d in z) for z in zip(*(x.dots for x in sub))])
    if name=='opening':
        print('Post-test diagnostic: first qualifying site per line, no multi-part locations')
        first={}
        for x in test:
            if all(isinstance(v,int) for v in x.left+x.right):
                first.setdefault((x.scan,x.line),x)
        match(first.values(),lambda x:x.left[-1]==75,lambda x:x.right)
    return predict


def main():
    train=list(sites(False))
    test=list(sites(True))
    with Path(__file__).with_name('audit.tsv').open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow((*Site._fields,'pool','left1','right2','left1_right2','left2_right2'))
        for kind in ('opening','cups','other'):
            tr=[x for x in train if x.kind==kind]
            te=[x for x in test if x.kind==kind]
            pred=report(tr,te,kind)
            for x in te:
                writer.writerow((*x,*(round(p,5) for p in pred(x))))


if __name__=='__main__': main()

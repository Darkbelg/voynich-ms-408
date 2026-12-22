"""Spacing, line transitions and tests from the published reading-book order."""
import csv, json, math
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path
from statistics import mean

HERE=Path(__file__).resolve().parent
RESERVE={s for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                       (167,168),(175,176),(191,192),(199,200)] for s in range(a,b+1)}
PARTS={128,132,156,164,165,171,179,181}
BANDS=[(3,42),(43,82),(83,120),(121,158),(159,182),(183,206)]
def fold(s):
    if s in RESERVE: return 0
    return next(i for i,(l,r) in enumerate(BANDS,1) if l<=s<=r)

def book():
    return json.loads((HERE.parent/'readings.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']

def write(path,rows):
    with path.open('w') as f:
        out=csv.DictWriter(f, fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def table(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

class Site:
    def __init__(self,ms,seg,idx):
        self.ms=ms
        self.seg=seg
        self.reason=''
        self.idx=idx
        self.ink=ms[0][0]
        self.part=ms[-1][3]
        self.codes=tuple(int(m[1][1:]) for m in ms) if all(m[1]!='?' and not m[4] for m in ms) else ()
        self.first=self.codes[0] if self.codes else None
        self.last=self.codes[-1] if self.codes else None
        self.box=tuple(fn(m[5][i] for m in ms) for i,fn in enumerate([min,min,max,max]))

class Row:
    def __init__(self,p,n,k,runs,reasons,start):
        self.s=p['scan']
        self.n=n
        self.kind=k
        self.sites=[]
        self.unsure=n in p.get('layout',{}).get('open',[]) and k!='label'
        self.bad=False
        for w,seg,bef,aft,j,ms in runs:
            for ink,it in groupby(ms,key=lambda m:m[0]):
                items=list(it)
                start+=len(items)
                self.sites.append(Site(items,seg,start-1))
            self.sites[-1].reason=next(reasons)
            self.bad |= self.sites[-1].reason=='inside'
        self.end=self.sites[-1].reason in ('layout','star','reviewed','lower','upper')
        self.next=None
        assert len({a.ink for a in self.sites})==len(self.sites)
    def contexts(self):
        sites=self.sites
        for i,a in enumerate(sites):
            last=i==len(sites)-1
            right=sites[i+1:i+6]
            left=sites[max(0,i-4):i+1]
            if last:
                if self.kind=='ring':
                    right=sites[:5] if i else []
                elif self.next: right=self.next.sites[:5]
            b=right[0] if right else None
            if last and self.kind!='ring':
                role='wrap' if b else 'edge'
            elif b is None: role='edge'
            elif a.seg!=b.seg and self.kind!='ring':role='join'
            else:role=self.kind
            yield a,b,role,left,right

def rows(pages):
    out={}
    for p in pages:
        div=iter(p['divisions'])
        rr=[]
        start=0
        for n,k,runs in p['lines']:
            r=Row(p,n,k,runs,div,start)
            start=r.sites[-1].idx+1
            if rr and k==rr[-1].kind=='line' and n==rr[-1].n+1:
                rr[-1].next=r
            rr.append(r)
        assert next(div,None) is None
        if rr:out[p['scan']]=rr
    return out

def distance(a,b,role):
    if not b or role in ('wrap','edge','join'):return None
    l,t,r,d=a.box
    x,y,u,v=b.box
    if role=='line':return x-r
    return round(math.hypot(max(0,x-r,l-u),max(0,y-d,t-v)),1)

def training(d):
    if d is not None:
        if 20<=d<=150:return 1
        if -25<=d<=6:return 0
    return None

def keys(l,r):
    a,b=l[-1],r[0]
    if not (a.last and b.first):return
    yield ('pair',a.last,b.first)
    if len(l)>1 and len(r)>1 and l[-2].seg==a.seg and r[1].seg==b.seg and l[-2].last and r[1].first:
        yield ('outer',l[-2].last,r[1].first)
        yield ('four',l[-2].last,a.last,b.first,r[1].first)
        if len(l)>2 and len(r)>2 and l[-3].seg==a.seg and r[2].seg==b.seg and l[-3].last and r[2].first:
            yield ('six',l[-3].last,l[-2].last,a.last,b.first,r[1].first,r[2].first)

def trans(r):
    return r.next and not (r.unsure or r.bad or r.next.bad)

def sample(rr):
    v=[Counter(),Counter()]
    lab=[Counter(),Counter()]
    end=[Counter(),Counter()]
    for row in rr:
        if row.kind=='label' and len(row.sites)>=3 and all(a.codes for a in row.sites):
            for i,a in enumerate(row.sites):
                lab[int(i==0)]['R',a.first]+=1
                lab[int(i==len(row.sites)-1)]['L',a.last]+=1
        if row.kind!='line' or row.bad: continue
        for a,b,role,l,r in row.contexts():
            if role=='line':
                y=training(distance(a,b,role))
                if y is not None:
                    v[y].update(keys(l,r))
                    if a.last and b.first:v[y][()]+=1
            if role=='wrap' and trans(row):
                c=end[int(row.end)]
                c[()]+=1
                for side,seq in [('L',l[::-1]),('R',r)]:
                    for j,m in enumerate(seq):
                        if m.codes:
                            c[side,j,m.last if side=='L' else m.first]+=1
                            c[side,j]+=1
    return v,lab,end

class Model:
    def __init__(self,parts):
        self.v,self.lab,self.end=[[Counter(),Counter()] for _ in range(3)]
        for pack in parts:
            for target,source in zip((self.v,self.lab,self.end),pack):
                for a,b in zip(target,source):a.update(b)
        self.base=self.v[1][()]/sum(t[()] for t in self.v)
        self.edge={}
        for side in 'LR':
            total=[sum(n for (k,_),n in t.items() if k==side) for t in self.lab]
            for k in set(self.lab[1]) | set(self.lab[0]):
                if k[0]==side:
                    self.edge[k]=math.log2((self.lab[1][k]+1)/(total[1]+20) / ((self.lab[0][k]+1)/(total[0]+20)))
    def score(self,l,r):
        ratio=pair=outer=None
        support=(0,0)
        if not r:return None,None,None,None,support
        for k in keys(l,r):
            u,v=self.v[0][k],self.v[1][k]
            n=u+v
            if k[0]=='pair':
                ratio=pair=(v+5*self.base)/(n+5)
                support=(v,n)
            elif k[0]=='outer':outer=(v+5*self.base)/(n+5)
            else:ratio=(v+15*ratio)/(n+15)
        label=self.edge.get(('L',l[-1].last),0)+self.edge.get(('R',r[0].first),0)
        return ratio,pair,outer,label,support
    def restart(self,l,r):
        out=[]
        for side,seq in [('L',l[::-1]),('R',r)]:
            v=[0.]*5
            for j,m in enumerate(seq):
                if not m.codes:continue
                k=(side,j,m.last if side=='L' else m.first)
                freq=[(c[k]+2)/(c[side,j]+40) for c in self.end]
                v[j]=math.log2(freq[1]/freq[0])
            out.append(v)
        return out

def fits(rs,which):
    samples={s:sample(rr) for s,rr in rs.items() if s not in RESERVE|PARTS}
    for f in which:
        yield f,Model(v for s,v in samples.items() if fold(s)!=f and (f or s not in (129,130)))

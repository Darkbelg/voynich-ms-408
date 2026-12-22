"""Development and locked evaluation from the visual book. Python standard library plus Node."""
import csv, hashlib, math, re, subprocess, sys
from collections import defaultdict, Counter
from pathlib import Path
from statistics import median
from functools import lru_cache

ROOT=Path(__file__).resolve().parent
DES=ROOT/'design'
RES=ROOT/'results'
READ=ROOT/'readers'
WORDS=ROOT.parent/'dictionary/10-review/visual/symbols/words.tsv'
def read(file, delimiter='\t'):
    with open(file) as f:
        yield from csv.DictReader(f, delimiter=delimiter)
def save(file, rows):
    rows=list(rows)
    with open(file,'w') as f:
        if rows:
            w=csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t',lineterminator='\n')
            w.writeheader()
            w.writerows(rows)

INDEX={int(x['order']):x for x in read(ROOT.parents[1]/'index.csv',',')}
def leaves(n):
    return set(map(int,re.findall('[0-9]+',INDEX[n]['yale_label'])))
def apart(ns):
    seen=set()
    out=[]
    for n in sorted(set(ns),key=lambda n:(len(leaves(n)),n)):
        if not (leaves(n)&seen):
            seen.update(leaves(n))
            out.append(n)
    return out

BOT='bloom blue red divided bulb'.split()
ANA='person pipe bath'.split()
SKY='star'
DRUG={'taper':'=G87 G3 G87 G54 G64 G75','ending':'=G87 G54 G64 G75','vessel':'+G87 G3 G57 G63'}
def split(test):
    return dict(flora=[i for i in range(4,114) if (min(leaves(i))%2==0)==test],
                figures=range(143,155) if test else range(135,143),
                sky=[129,130,131,132] if test else [121,122,123,124,126],
                pharma=[*range(161,167),*range(178,183)] if test else [175,176])

class Run:
    def __init__(self,n,r,source,items):
        self.n,self.r,self.items=n,r,items
        self.segment=int(source['segment'])
        self.before,self.after=source['before'],source['after']
        self.strict='possible' not in self.before+self.after
        self.seq=tuple('?' if m[6]=='1' else m[3] for m in items)
        self.x=(min(int(m[7]) for m in items)+max(int(m[9]) for m in items))/2
        self.y=(min(int(m[8]) for m in items)+max(int(m[10]) for m in items))/2
        self.keys=set()
        if len(self.seq)>1 and '?' not in self.seq:
            self.keys.add('='+' '.join(self.seq))
        for size in (2,3):
            for i in range(len(self.seq)-size+1):
                sub=self.seq[i:i+size]
                if '?' not in sub: self.keys.add('+'+' '.join(sub))
    def distance(self,x,y):
        return math.hypot(self.x-x,self.y-y)
    def details(self):
        return dict(scan=self.n,run=self.r,seq=' '.join(self.seq),before=self.before,after=self.after,
                    segment=self.segment,x=self.x,y=self.y,ink=' '.join(m[2] for m in self.items),
                    variants=' '.join(m[4] or '-' for m in self.items))

def corpus(scans):
    rows=defaultdict(list)
    plain=subprocess.check_output(['node',str(ROOT/'display.cjs'),*map(str,scans)],text=True)
    for line in plain.splitlines():
        m=line.split('\t')
        rows[int(m[0]),int(m[1])].append(m)
    book=defaultdict(dict)
    for source in read(WORDS):
        n,r=int(source['scan']),int(source['word'])
        items=rows.get((n,r))
        if not items or source['features'] or source['span'] or any(m[11]=='1' for m in items):
            continue
        if int(source['segment'])>=900: continue
        book[n][r]=Run(n,r,source,items)
    assert all(n in book for n in scans), set(scans)-set(book)
    return book

def getrows(kind,who,scans):
    for f in sorted(READ.glob(kind+'-'+who+'*.tsv')):
        for row in read(f):
            n=int(row['scan'])
            if n in scans:
                yield n,row

def flora(scans):
    a,b=({n:r for n,r in getrows('flora',who,scans)} for who in 'ab')
    assert set(a)==set(b)==set(scans)
    return {n:(a[n],b[n]) for n in scans}

def captions(kind,scans,book):
    maps=[]
    for who in 'ab':
        by_id=defaultdict(set)
        covered=set()
        for n,row in getrows(kind,who,scans):
            covered.add(n)
            if row['class']=='none':continue
            x,y=float(row['x']),float(row['y'])
            w=min(book[n].values(),key=lambda z:z.distance(x,y))
            if w.distance(x,y)<=130:by_id[n,w.r].add(row['class'])
        assert covered==set(scans),set(scans)-covered
        maps.append({k:next(iter(v)) if len(v)==1 else 'mixed' for k,v in by_id.items()})
    return maps

def named(a,b,who):
    return (a if a==b else None) if who=='both' else {'a':a,'b':b}[who]

def observations(s,book,who,test,strict=False):
    """Each observation is (scan, class, label present, runs)."""
    groups={k:[] for k in BOT+ANA+[SKY]}
    for n,(a,b) in flora(s['flora']).items():
        if named(a['plant'],b['plant'],who)!='1': continue
        for k in BOT:
            v=named(a[k],b[k],who)
            if v in ('1','0'):
                groups[k].append((n,v,int(v),[w for w in book[n].values() if w.strict or not strict]))
    for kind in ['figures','sky']:
        a,b=captions(kind,s[kind],book)
        marked=set(a)|set(b)
        lengths=Counter((n,r.segment) for n in s[kind] for r in book[n].values())
        for n,r in sorted(marked):
            w=book[n][r]
            label=named(a.get((n,r)),b.get((n,r)),who)
            if strict and not w.strict:continue
            if kind=='figures' and label in ANA:
                for k in ANA:
                    groups[k].append((n,label,int(label==k),[w]))
            if kind=='sky' and label==('pair' if test else 'star'):
                choices=[z for z in book[n].values() if (n,z.r) not in marked
                         and lengths[n,z.segment]>=4 and (z.strict or not strict)]
                if not choices:continue
                ctrl=min(choices,key=lambda z:(abs(len(z.seq)-len(w.seq)),z.distance(w.x,w.y)))
                groups[SKY].extend([(n,label,1,[w]),(n,'comparison',0,[ctrl])])
    return groups

@lru_cache(None)
def fisher(h,p,f,q):
    # h hits out of p targets, f hits out of q contrasts
    k=h+f
    return sum(math.comb(p,i)*math.comb(q,k-i) for i in range(h,min(p,k)+1))/math.comb(p+q,k)

def choices(obs,minimum):
    sets=defaultdict(list)
    p=sum(row[2] for row in obs)
    q=len(obs)-p
    for n,label,v,ws in obs:
        for key in set().union(*(w.keys for w in ws)):
            sets[key].append((n,v))
    out=[]
    for key,ex in sets.items():
        h=sum(v for n,v in ex)
        f=len(ex)-h
        if len(ex)<minimum or h*q<=f*p or len(apart(n for n,v in ex))<2:continue
        out.append(dict(key=key,h=h,pos=p,f=f,neg=q,tail=fisher(h,p,f,q),
                        leaves_hit=len(apart(n for n,v in ex if v))))
    return sorted(out,key=lambda a:(a['tail'],a['key'][0]!='=',-a['key'].count(' '),a['key']))

def load(test):
    s=split(test)
    return s,corpus([n for scans in s.values() for n in scans])

def select():
    s,book=load(False)
    groups=observations(s,book,'both',False)
    ranks=[]
    frozen=[]
    for k,obs in groups.items():
        options=choices(obs,4 if k in BOT else 3)
        ranks.extend(dict(target=k,**row) for row in options)
        picked=options[0]['key'] if options else '-'
        frozen.append(dict(target=k,key=picked))
        print(k,len(obs),'ranked',len(options),options[:1])
    frozen.extend(dict(target=k,key=v) for k,v in DRUG.items())
    save(DES/'development.tsv',ranks)
    save(DES/'predictions.tsv',frozen)
    files=['design/development.tsv','design/predictions.tsv','design/rules.md','design/split.md',
           'display.cjs','../parallel/viewer.js','../parallel/book.js','../parallel/parts.js',
           '../dictionary/10-review/visual/symbols/words.tsv']
    files+=sorted(str(p.relative_to(ROOT)) for p in READ.glob('*.tsv'))
    files+=[f'../parallel/data/{n:03}.js' for t in (False,True) for ns in split(t).values() for n in ns]
    with (DES/'lock.sha256').open('w') as f:
        for path in files:
            print(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),path,sep='  ',file=f)

if __name__=='__main__':select()

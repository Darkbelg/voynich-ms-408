"""Entry stars and repeated sequences at turns, before testing internal copies."""
from hashlib import sha256
from itertools import groupby
from collections import Counter, defaultdict
from statistics import mean
from math import log
from ..model import book, rows, HERE, table, write
from ..twosides19.base import STAR, HELD, SCANS, leaf, box, ids
from ..distances.find import full, gap
OUT=HERE/'stop22'
SHA='0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84'

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition21')

class Window:
    def __init__(self,r,a,b,role,blank=None):
        self.s,self.row,self.leaf=r.s,r.n,leaf(r.s)
        self.role,self.blank=role,blank
        self.a,self.b=a,b
        self.cut=a[-1].ink
        self.start=b[0].ink
        self.u,self.v=tuple(map(full,a[::-1])),tuple(map(full,b))
        self.gap=gap(a[-1],b[0]) if role=='inside' else None
        self.pos=(1+r.sites.index(a[-1]))/len(r.sites)
    def key(self,k=2):
        return self.u[:k], self.v[:k]
    def loc(self,i,j):
        a,b=self.a[-i:],self.b[:j]
        return dict(scan=self.s,row=self.row,leaf=self.leaf,role=self.role,first=a[0].ink,cut=self.cut,
                    start=self.start,last=b[-1].ink,boxA=box(a),boxB=box(b),gap=self.gap,blank=self.blank)

def extract(ps,strict):
    rr=rows(ps)
    for s in sorted(SCANS):
        p=ps[s-1]
        def good(r):
            return r is not None and r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
        def arm(seq):
            a=[]
            for x in seq:
                if not x.codes:break
                if a:
                    if x.seg!=a[-1].seg:break
                    d=gap(a[-1],x) if x.idx>a[-1].idx else gap(x,a[-1])
                    if d>150 or (strict and d< -25):break
                a.append(x)
            return a
        if s in STAR:
            byrow={r.n:r for r in rr[s] if good(r)}
            for t in table(HERE/'turn21/lines.tsv'):
                if int(t['scan'])!=s or t['valid']!='1' or t['blocked']=='1':continue
                n=int(t['row'])
                if n-1 not in byrow or n not in byrow:continue
                r=byrow[n-1]
                assert r.next==byrow[n]
                a=arm(r.sites[::-1][:8])[::-1]
                b=arm(r.next.sites[:8])
                if min(len(a),len(b))>=2:
                    z=Window(r,a,b,'star' if int(t['retained']) else 'ordinary',float(t['blank']))
                    assert (z.cut,z.start)==(int(t['cut']),int(t['start']))
                    yield z
        for r in rr[s]:
            if not good(r):continue
            for _,u in groupby(r.sites,key=lambda x:x.seg):
                u=list(u)
                for i in range(4,len(u)-3):
                    d=gap(u[i-1],u[i])
                    if d>150 or (strict and d< -25):continue
                    a=arm(u[max(2,i-8):i][::-1])[::-1]
                    b=arm(u[i:min(i+8,len(u)-2)])
                    if min(len(a),len(b))>=2:yield Window(r,a,b,'inside')

def features(z):
    yield 'pair',z.key()
    yield 'closing',z.u[:2]
    yield 'opening',z.v[:2]
    yield 'first',z.v[0]
    yield 'facing',z.key(1)
    if min(len(z.u),len(z.v))>=3:
        yield 'away',(z.u[1:3],z.v[1:3])
        yield 'six',z.key(3)

def scores(turns):
    for held in sorted({z.leaf for z in turns}):
        train=[z for z in turns if z.leaf!=held and z.leaf not in HELD]
        counts=Counter((k,v,z.role) for z in train for k,v in features(z))
        totals=Counter((k,z.role) for z in train for k,v in features(z))
        for z in turns:
            if z.leaf!=held:continue
            z.scores={}
            for k,v in features(z):
                a,b=counts[k,v,'star'],counts[k,v,'ordinary']
                m,n=totals[k,'star'],totals[k,'ordinary']
                z.scores[k]=log((a/m+5/(m+n))/(b/n+5/(m+n)))
                if k=='pair':z.support=(a,b)
            z.scores['separate']=z.scores['closing']+z.scores['opening']
            z.scores['blank']=z.blank

def rank(turns):
    ranked=[]
    for panel in ['all','full','sameFirst']:
        for star in turns:
            if star.role!='star':continue
            others=[z for z in turns if z.s==star.s and z.role=='ordinary' and abs(z.row-star.row)>1]
            if panel!='all':
                others=[z for z in others if max(z.blank,star.blank)<.15 and abs(z.blank-star.blank)<=.05]
            if panel=='sameFirst':
                others=[z for z in others if z.v[0]==star.v[0]]
            for k,v in star.scores.items():
                usable=[z for z in others if k in z.scores]
                if not usable:continue
                vals=[z.scores[k] for z in usable]
                wins=sum(v>t for t in vals)
                ties=sum(v==t for t in vals)
                ranked.append(dict(panel=panel,feature=k,scan=star.s,leaf=star.leaf,cut=star.cut,others=len(vals),
                                   wins=wins,ties=ties,rate=(wins+.5*ties)/len(vals),controls=ids(z.cut for z in usable)))
    write(OUT/'rank.tsv',ranked)
    out=[]
    for g in ['development','reserve']:
        for panel,feat in sorted(set((r['panel'],r['feature']) for r in ranked)):
            a=[r for r in ranked if (r['leaf'] in HELD)==(g=='reserve') and (r['panel'],r['feature'])==(panel,feat)]
            if not a:continue
            leaves=sorted(set(r['leaf'] for r in a))
            rates=[mean(t['rate'] for t in a if t['leaf']==s) for s in leaves]
            out.append(dict(sample=g,panel=panel,feature=feat,stars=len(a),comparisons=sum(t['others'] for t in a),
                            ties=sum(t['ties'] for t in a),leaves=len(leaves),aboveHalf=sum(t>.5 for t in rates),
                            belowHalf=sum(t<.5 for t in rates),mean=round(mean(rates),5),
                            byLeaf=' '.join(f'{s}={x:.4f}' for s,x in zip(leaves,rates))))
    write(OUT/'scores.tsv',out)

def common(u,v):
    return next((i for i,(l,r) in enumerate(zip(u,v)) if l!=r),min(len(u),len(v)))

def repeats(turns,inside):
    census=[]
    repeated=[]
    copies=[]
    long=[]
    for k in range(1,9):
        groups=defaultdict(list)
        for t in turns:
            if min(len(t.u),len(t.v))>=k:groups[t.key(k)].append(t)
        for z in inside:
            if min(len(z.u),len(z.v))>=k and z.key(k) in groups:groups[z.key(k)].append(z)
        for role in ('star','ordinary'):
            stats=Counter()
            for v in groups.values():
                a=[t for t in v if t.role==role]
                if not a:continue
                b=[t for t in v if t.role=='inside' and any(t.leaf!=x.leaf for x in a)]
                count=len({x.leaf for x in a})
                stats['turns']+=len(a)
                stats['types']+=1
                stats['repeated']+=int(count>=2)
                stats['withCopy']+=int(bool(b))
                stats['copies']+=len(b)
                stats['wide']+=sum(z.gap>=20 for z in b)
                if k==6:
                    for t in a:
                        for z in b:
                            if t.leaf==z.leaf:continue
                            i,j=common(t.u,z.u),common(t.v,z.v)
                            long.append(dict(left=i,right=j,**t.loc(i,j),**{'copy_'+k:v for k,v in z.loc(i,j).items()}))
                if role!='star' or k<2:continue
                if count>=2:
                    for t in v:
                        if t.role!='inside' or t in b:
                            repeated.append(dict(width=k,anchor=a[0].cut,starLeaves=count,**t.loc(k,k)))
                if k==2:
                    for t in a:
                        for z in b:
                            if t.leaf==z.leaf:continue
                            i,j=common(t.u,z.u),common(t.v,z.v)
                            copies.append(dict(left=i,right=j,turn=t.cut,next=t.start,**z.loc(i,j)))
            census.append(dict(width=k,role=role,**stats))
    write(OUT/'long.tsv',long)
    write(OUT/'census.tsv',census)
    write(OUT/'repeated.tsv',repeated)
    write(OUT/'copies.tsv',sorted(copies,key=lambda t:-(t['left']+t['right'])))

def internal(turns,inside):
    refs=defaultdict(list)
    for t in turns:
        if t.leaf not in HELD:refs[t.key()].append(t)
    clusters=defaultdict(list)
    for z in inside:
        y={t.role for t in refs[z.key()] if t.leaf!=z.leaf}
        if len(y)!=1:continue
        side=next(iter(y))
        clusters[z.s,z.key(1),int(5*z.pos),side].append(z)
    matched=[]
    for (s,key,band,role),v in clusters.items():
        if role!='star':continue
        others=clusters.get((s,key,band,'ordinary'),[])
        for z in v:
            a=[t for t in others if t.row!=z.row]
            if not a:continue
            matched.append(dict(**z.loc(2,2),band=band,wide=int(z.gap>=20),others=len(a),
                                baseline=mean(t.gap>=20 for t in a),controls=ids(t.cut for t in a)))
    write(OUT/'internal.tsv',matched)
    out=[]
    bycut={z.cut:z.gap for z in inside}
    assert len(bycut)==len(inside)
    for g in ('development','reserve'):
        t=[r for r in matched if (r['leaf'] in HELD)==(g=='reserve')]
        for threshold in (10,15,20,25):
            vals=defaultdict(list)
            for r in t:
                vals[r['leaf']].append((r['gap']>=threshold,mean(bycut[int(k)]>=threshold for k in r['controls'].split())))
            x=[mean(a for a,b in v) for v in vals.values()]
            y=[mean(b for a,b in v) for v in vals.values()]
            out.append(dict(sample=g,threshold=threshold,leaves=len(vals),matches=len(t),controls=len(set(k for r in t for k in r['controls'].split())),
                            observed=round(mean(x),5),baseline=round(mean(y),5),better=sum(a>b for a,b in zip(x,y)),worse=sum(a<b for a,b in zip(x,y))))
    write(OUT/'internal-scores.tsv',out)

def run(ps, strict):
    global OUT
    OUT=HERE/'stop22'
    if strict:
        OUT=OUT/'limited'
        OUT.mkdir(exist_ok=True)
    a=list(extract(ps,strict))
    turns=[t for t in a if t.role!='inside']
    inside=[t for t in a if t.role=='inside']
    print(Counter(t.role for t in a))
    scores(turns)
    sources={int(t['scan']):t for t in table(HERE/'twosides19/sources.tsv')}
    assert all(s in sources and ps[s-1]['yale']==sources[s]['yale'] for s in SCANS)
    write(OUT/'sources.tsv',[sources[s] for s in sorted(SCANS)])
    write(OUT/'turns.tsv',[dict(**t.loc(2,2),pairStars=t.support[0],pairOthers=t.support[1],
                                **{'score_'+k:t.scores.get(k) for k in ['pair','closing','opening','first','facing','away','six','separate']}) for t in turns])
    rank(turns)
    repeats(turns,inside)
    internal(turns,inside)
if __name__=='__main__':
    ps=edition()
    run(ps,False)
    run(ps,True)

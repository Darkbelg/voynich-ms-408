"""Recount exact cross-leaf turns without using the study's match or score routines."""
from pathlib import Path
from collections import defaultdict
from statistics import mean
from fractions import Fraction
from itertools import combinations
import re,sys
out=Path(__file__).resolve().parent
src=out.parents[1]
sys.path.insert(0,str(src.parents[1]))
from evidence.model import rows,table,PARTS
from evidence.carry.previous import pages
ps=pages('edition14')
leaves={p['scan']:set(re.findall(r'(\d+)[rv]',p['label'])) for p in ps}
rr=rows(ps)
raw={int(t['last']):t for t in table(src.parent/'direct15/turns.tsv') if t['clear']=='1'}
stable={int(t['last']) for t in table(src/'stable.tsv')}
def key(v):
    return tuple(tuple(tuple(tuple(m[1:3]) for m in a.ms) for a in g) for g in v)
def close(a,b):
    if len(a)==len(b):return sum(i!=j for i,j in zip(a,b))<2
    x,y=sorted((a,b),key=len)
    return any(x==y[:i]+y[i+1:] for i in range(len(y)))
def sample(v,ev):
    k=key(v)
    level=0 if any(ev[a.idx][1]=='open' for g in v for a in g[:-1]) else 1 if any(close(x,y) for x,y in combinations(k,2)) else 2
    return k,level
def good(v):
    return all(a.codes for g in v for a in g)
def groups(r,ev):
    v=[[]]
    for a in r.sites:
        v[-1].append(a)
        if ev[a.idx][0]=='space':v.append([])
    return [g for g in v if g]
def valid(r,p):
    return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
copies=set()
expected=list(table(src/'entries.tsv'))
for n in (1,2):
    mids=defaultdict(list)
    turns=[]
    for s,rs in rr.items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        ev=p['evidence']
        for r in rs:
            if not valid(r,p):continue
            u=groups(r,ev)
            for i in range(1,len(u)-2*n):
                v=u[i:i+2*n]
                if u[i-1][-1].seg!=u[i+2*n][0].seg or not good(v):continue
                k,l=sample(v,ev)
                mids[k].append((s,v[n-1][-1].ink,l))
            at=r.sites[-1].ink
            if at not in raw or not r.next or not valid(r.next,p):continue
            w=groups(r.next,ev)
            if min(len(u),len(w))<=n or u[-1][-1].seg!=u[-n-1][-1].seg or w[0][0].seg!=w[n][0].seg:continue
            v=u[-n:]+w[:n]
            if good(v):
                k,l=sample(v,ev)
                turns.append((s,at,k,l))
    for j,mode in enumerate(('all','closed','distinct')):
        inside=sum(l>=j for iv in mids.values() for _,_,l in iv)
        for star,kind in enumerate(('wrap','star')):
            tests={a:[b for t,b,h in mids.get(k,[]) if h>=j and s!=t and not leaves[s]&leaves[t]]
                   for s,a,k,l in turns if l>=j and int(raw[a]['star'])==star}
            hits={a:v for a,v in tests.items() if v}
            if star and not j:
                copies.update((a,n,b) for a,v in hits.items() for b in [a,*v])
            ref=next(t for t in expected if (t['side'],t['kind'],t['mode'])==(str(n),kind,mode))
            assert (len(tests),inside,len(hits))==tuple(int(ref[k]) for k in ('turns','inside','full'))
            print(n,mode,kind,len(hits),len(tests),'stable',len(stable&hits.keys()),len(stable&tests.keys()))
assert copies=={tuple(int(t[k]) for k in ('star','side','at')) for t in table(src/'copies.tsv')}
print(sorted(copies))

# Rebuild loop residuals from assigned sites in 15 px groups on the same scan.
from itertools import groupby
def rates(rs):
    samples=defaultdict(lambda:defaultdict(list))
    for r in rs:
        for _,seg in groupby(r.sites,key=lambda a:a.seg):
            u=list(seg)
            cuts=[i for i in range(1,len(u)) if u[i].box[0]-u[i-1].box[2]>=15]
            for i,j in zip(cuts,cuts[1:]):
                if j-i<3 or j<4 or not u[j].codes or not u[j-4].codes:continue
                if max(u[h].box[0]-u[h-1].box[2] for h in (i,j))>150:continue
                if not all(a.codes for a in u[i:j]):continue
                if u[j-3].codes!=(296,) or u[j-2].codes not in ((64,),(296,)) or u[j-1].codes!=(75,):continue
                stem=tuple(tuple(m[2] or m[1] for m in a.ms) for a in u[i:j-2])
                samples[stem][r.n].append(Fraction(u[j-2].first==64))
    residuals=defaultdict(list)
    for d in samples.values():
        if len(d)<2:continue
        means={i:mean(v) for i,v in d.items()}
        for i,v in means.items():residuals[i].append((len(d)*v-sum(means.values()))/(len(d)-1))
    return {i:mean(v) for i,v in residuals.items()}

values={}
for s in {int(t['scan']) for t in raw.values()}:
    rs=[r for r in rr[s] if valid(r,ps[s-1])]
    scores=rates(rs)
    for r in rs:
        if r.next not in rs:continue
        a=r.sites[-1]
        if a.ink not in raw:continue
        b=r.next.sites[0]
        i=r.next.n
        assert str(scores.get(i,''))==raw[a.ink]['score']
        values[s,i]=(scores.get(i),len(r.next.sites),-len(r.sites),int(b.first==7),int(a.last==9))
assert len(values)==sum(bool(t['published']) for t in raw.values())
source={(int(t['scan']),int(t['row'])):t for t in raw.values() if t['published']}
for rule in ('record','first','three','stable','strict'):
    use=set(values)
    for t in table(src/'alignment.tsv'):
        s,n=int(t['scan']),int(t['row'])
        if not n:continue
        for anchor in ('first','three'):
            if rule not in (anchor,'stable','strict'):continue
            if int(t[anchor])!=n or (rule=='strict' and float(t[anchor+'_extra'])<=15):
                use.difference_update((s,i) for i in [n,int(t[anchor]),int(t[anchor+'_other'])])
    if rule=='stable':assert {int(source[k]['last']) for k in use}==stable
    marked={k for k in use if source[k]['star']=='1'}
    for scope in ('all','full'):
        votes=defaultdict(list)
        for a in marked:
            for b in use-marked:
                if a[0]!=b[0] or abs(a[1]-b[1])<2:continue
                if scope=='full' and any(source[k]['short']=='1' for k in (a,b)):continue
                x,y=values[a],values[b]
                if None in (x[0],y[0]) or max(abs(x[i]-y[i]) for i in (1,2))>5:continue
                votes[a].append(tuple(((i>j)+(i>=j))/2 for i,j in zip(x,y)))
        for i,f in enumerate(('loop','current','prior','G7','G9')):
            score=mean(mean(v[i] for v in group) for group in votes.values())
            ref=next(t for t in table(src/'stable-scores.tsv') if (t['criterion'],t['scope'],t['method'])==(rule,scope,f))
            assert (len(use),len(marked),sum(map(len,votes.values())),len(votes),round(score,5))==tuple(float(ref[k]) for k in ('eligible','marked','pairs','stars','score'))
        print(rule,scope,len(use),len(marked),len(votes),'verified all five scores')

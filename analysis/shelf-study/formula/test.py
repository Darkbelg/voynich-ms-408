"""Reproduce the registered comparison and supplementary searches."""
from pathlib import Path
import sys
import random
import itertools
from collections import Counter, defaultdict
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from corpus import HOLD, load, ok, bbox, read, table
BOT=('herbal','ingredient')
KEEP=BOT+('stars','water')
index=read(HERE.parents[2]/'index.csv',',')
def locus(r,j,k):
    return f"{r.id}/{index[r.s-1]['yale_label']}/{r.m[j][0]}-{r.m[k-1][0]}/"+','.join(map(str,bbox(r.m[j:k])))
def span(ref):
    pieces=[]
    for r,seq in itertools.groupby(ref,key=lambda q:q[0]):
        cells=list(seq)
        pieces.append(locus(r,cells[0][1],cells[-1][2]))
    return ' '.join(pieces)
def lines(rows,mode):
    """Preserve run and line locations. Code 0 prevents crossing an excluded run."""
    code={():0}
    sections=[]
    previous=None
    for r in rows:
        t=getattr(r,'base' if mode=='base' else 'strict')
        linked=(previous and previous.k==r.k=='line' and previous.s==r.s and
                previous.n+1==r.n and previous.e[-1][0]!='stop' and not r.star)
        line=[]; ref=[]
        cuts=sorted(r.trial) if mode=='trial' else r.groups
        end=0
        for j,k in cuts:
            if end<j:
                line.append(0);ref.append((r,end,j))
            token=t[j:k] if ok(r,j,k) else ()
            line.append(code.setdefault(token,len(code)));ref.append((r,j,k))
            end=k
        if end<len(r.m):
            line.append(0);ref.append((r,end,len(r.m)))
        if not linked:sections.append((r,[],[]))
        sections[-1][1].append((line,[i for i in range(1,len(line)-1) if line[i]]))
        sections[-1][2].extend(ref)
        previous=r
    return sections,list(code)
def frames(sections,words):
    out=defaultdict(list)
    for row,lines,ref in sections:
        seq=sum((x for x,p in lines),[])
        for i in range(len(seq)-3):
            a,b=seq[i:i+2]
            if not (a and b): continue
            for j in range(i+2,min(len(seq)-1,i+8)):
                c,d=seq[j:j+2]
                if not (c and d):break
                key=(a,b,c,d)
                if len(set(key))<3 or sum(len(words[x]) for x in key)<12:continue
                out[key].append((ref[i:j+2],tuple(seq[i+2:j])))
    return out
def eligible(r,fit):
    return r.k=='line' and (r.s not in HOLD if fit else r.s in HOLD) and r.d in (BOT if fit else KEEP)
def by_scan(rows):return {s[0][0].s for s,g in rows}
def matched(a):
    return [k for k,v in a.items() if any(eligible(s[0][0],True) for s,g in v) and any(eligible(s[0][0],False) for s,g in v)]
def score(sections,fit,rng=None):
    seen=set()
    for r,block,_ in sections:
        seq=[]
        for line,ix in block:
            if rng and len(ix)>1:
                line=line.copy()
                values=[line[i] for i in ix];rng.shuffle(values)
                for i,x in zip(ix,values):line[i]=x
            seq.extend(line)
        for i in range(len(seq)-3):
            pair=(seq[i],seq[i+1])
            if pair not in fit:continue
            for j in range(i+2,min(len(seq)-1,i+8)):
                c,d=seq[j],seq[j+1]
                if not (c and d):break
                if (c,d) in fit[pair]:seen.add(pair+(c,d))
    return seen
def registered(F,sections):
    fit=defaultdict(set)
    for k,v in F.items():
        if any(eligible(s[0][0],True) for s,g in v):fit[k[:2]].add(k[2:])
    reserve=[s for s in sections if eligible(s[0],False)]
    hits=score(reserve,fit)
    assert hits==set(matched(F))
    rng=random.Random(419)
    controls=[len(score(reserve,fit,rng)) for _ in range(499)]
    print('fit frames',sum(map(len,fit.values())),'reserve',sum(any(eligible(s[0][0],False) for s,g in v) for v in F.values()),'hits',len(hits),'null',sorted(Counter(controls).items()),'p',(1+sum(x>=len(hits) for x in controls))/500)
    for h in hits:print('hit',[(span(s),len(g)) for s,g in F[h]])
def describe(F,words,mode,write):
    out=[]
    for k,v in F.items():
        if len(by_scan(v))<2:continue
        for (s,g),(u,h) in itertools.combinations(v,2):
            r,t=s[0][0],u[0][0]
            if r.s==t.s: continue
            x,y=sorted([('plant' if z.d in BOT else z.d) if z.k=='line' else z.k for z in [r,t]])
            out.append(dict(pair=x+'-'+y,signs=sum(len(words[x]) for x in k),scans=len(by_scan(v)),different=int(g!=h),gap1=len(g),gap2=len(h),first=span(s),second=span(u)))
    print(mode,'cross-scan pairs',Counter(q['pair'] for q in out),'reserve hits',len(matched(F)),'3+ scans, varying gap',sum(len(by_scan(v))>=3 and len(set(g for _,g in v))>=2 for v in F.values()))
    if write and out:table(HERE/(mode+'.tsv'),sorted(out,key=lambda q:-q['signs']))
if __name__=='__main__':
    release='--release' in sys.argv
    rows=load(release)
    for mode in ['strict','base','trial']:
        S,W=lines(rows,mode)
        F=frames(S,W)
        describe(F,W,mode,release)
        if release and mode=='strict':registered(F,S)

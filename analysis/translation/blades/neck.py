"""Short inscription 16110701. Retain the book's cuts as well as an unbroken search."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'crowns'))
from coil import *
from math import perm
D=Path(__file__).resolve().parent
def put(name,rr,cols=None):save(D/(name+'.tsv'),rr,cols)
T=('G87','G3','G57','G54')
Y=('G64','G75')
Z=('G64','G57','G54')
J=T+Y
K=T+Z
N=('G87','G3','G296','G57','G63')
Q={'arch':T[2:],'curl':N[-2:],'four':T,'nettle':N,'start':T[:2]}
CROSS=[('G4','G75'),('G4','G296','G75')]
def inkdict(pp):
    v=defaultdict(list)
    for ll in pp.values():
        for l in ll:
            for m in l:v[m.word].append(m)
    return v
def span(w,a):
    return [i for i in range(len(w)-len(a)+1) if w[i:i+len(a)]==a]
def local(pp):
    v=inkdict(pp)
    results=[];assocs=[]
    for group,source in [('specimen','labels/queries.tsv'),('vessel','vessels/inscriptions.tsv')]:
        for r in rows(HERE/source):
            if group=='specimen':key,ws,items=r['label_id'],r['words'],r['drawings']
            else:key,ws,items=r['vessel'],r['run'],r['site']
            if not ws:continue
            u=sum((v[int(a)] for a in ws.split()),[])
            assert u
            for style in styles:
                ww=encode(u,style)
                rr={k:int(bool(span(ww,x))) for k,x in Q.items()}
                joined={k:' '.join(str(i+1) for i in span(ww,x)) for k,x in [('six',J),('seven',K)]}
                plus={k+'cross':int(any(span(ww,c+x) for c in CROSS)) for k,x in [('four',T),('nettle',N)]}
                results.append(dict(kind=group,item=key,also=items,style=style,ok=int(clean(u)),**rr,**joined,**plus,**location(u)))
    put('labels',results)
    for place,ll in contexts(pp).items():
        for l in ll:
            for w in (J,K,J+K,K+J):
                for i in span(word(l),w):
                    mm=l[i:i+len(w)]
                    assocs.append(dict(place=place,n=len(mm),ok=int(clean(mm)),**location(mm)))
    put('shelves',assocs)
@lru_cache(None)
def law(n,a,b):
    # A and B have different readings. Distinct AB transitions cannot overlap.
    # Select j of the a labelled A positions and j of b B's, assign them
    # pairwise and collapse those ordered pairs. Invert binomial moments.
    h={0:1.}
    for j in range(1,min(a,b)+1):h[j]=comb(a,j)*perm(b,j)/perm(n,j)
    p={i:sum((-1)**(j-i)*comb(j,i)*h[j] for j in range(i,min(a,b)+1)) for i in h}
    assert abs(sum(p.values())-1)<1e-8 and min(p.values())>-1e-8
    return p
def shuffle(observations):
    h={0:1.}
    for _,n,a,b,obs in observations:
        if not a*b:continue
        z=defaultdict(float)
        for i,p in law(n,a,b).items():
            for j,q in h.items():z[i+j]+=p*q
        h=z
    expected=sum(a*b/n for _,n,a,b,k in observations)
    obs=sum(k for _,n,a,b,k in observations)
    p=sum(u for i,u in h.items() if i>=obs)
    return dict(lines=sum(int(a*b>0) for _,n,a,b,k in observations),before=sum(a for _,n,a,b,k in observations),after=sum(b for _,n,a,b,k in observations),
                hits=obs,expected=round(expected,5),tail=round(p,7),p8=round(min(1,8*p),7))
def neighbours(pp):
    windows=[];res=[];more=[]
    terms={'six':J,'seven':K,'both':J+K,'reverse':K+J}
    specs={'short':(T,Y),'long':(T,Z),'joined':(J,K),'back':(K,J)}
    for mode in ['index','trial']:
        by=defaultdict(list)
        for s,ll in pp.items():
            for l in ll:
                U=list(units([l],mode))
                z=[word(u) if clean(u) else None for u in U]
                for i,w in enumerate(z):
                    if w not in (T,J,K):continue
                    more.append(dict(mode=mode,kind=l[0].kind,slot=i+1,total=len(U),prev=side(U,i-1),after=side(U,i+1),next2=side(U,i+2),next3=side(U,i+3),**location(U[i])))
                for k,v in terms.items():
                    for i in span(word(l),v):
                        u=l[i:i+len(v)]
                        cuts=[j+1 for j,m in enumerate(u) if m.after] if mode=='index' else [j+1 for j,m in enumerate(u) if m.trial!='none']
                        if i+len(v)==len(l) and len(v) not in cuts:cuts.append(len(v))
                        start=any(g[0]==u[0] for g in U)
                        splits=' '.join(map(str,cuts))
                        windows.append(dict(mode=mode,form=k,kind=l[0].kind,ok=int(clean(u)),start=int(start),end=int(len(v) in cuts),cuts=splits,
                            gap4=u[4].box[0]-u[3].box[2],left=string(word(l[max(0,i-5):i])),right=string(word(l[i+len(v):i+len(v)+5])),**location(u)))
                if l[0].kind!='line' or s in (161,164) or len(U)<2:continue
                for k,(a,b) in specs.items():
                    if a in z or b in z:by[k].append((s,len(z),z.count(a),z.count(b),len(span(tuple(z),(a,b)))))
        for k in specs:
            for subset in ['all','early','late']:
                data=[r for r in by[k] if subset=='all' or (r[0]<159)==(subset=='early')]
                res.append(dict(mode=mode,test=k,subset=subset,**shuffle(data)))
    put('adjacent',res);put('six',windows);put('next',more)
if __name__=='__main__':
    pp=pages()
    local(pp)
    neighbours(pp)

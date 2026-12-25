"""Look for similar broad matches without selecting the final curls or relying on the third ending."""
from stream import *
from itertools import product
cap,ok=sets('index')
def prem(g):return g[:-1]
def potentials(n,actual=0):
    # For 0 permit all starts, for 1 require that both source and target have at least one sign after the fixed portion.
    # For 2 ask that the first two have the common insertion. No requirement on last group beyond first 3.
    cand=defaultdict(list)
    for z in poolwindows('index',n,False):
        r=keyset(z)
        if not all(len(k)>=2+int(actual>0) for k in r):continue
        cand[tuple(t[:2] for t in r)].append((r,z))
    return cand
def foo(q,pool,actual=0):
    a=keyset(q);aa=tuple(t[:2] for t in a)
    for r,z in pool[aa]:
        if all(x[:len(t)-1]==prem(t) and len(x)>=len(t)-1+int(actual>0) for t,x in zip(a,r)):
            yield z
def neighbours():
    rows0=[];sum0=[];modes=[]
    old=None
    for actual in [0,1]:
        cand=potentials(3,actual)
        for label in ('usually','anyfinal','firsttwo'):
            total=0;found=0;homes=0;totalhits=0
            for (s,k),gs in cap.items():
                for j in range(len(gs)-2):
                    q=gs[j:j+3]
                    if any(not clean(g) or len(g)<3 for g in q):continue
                    if label=='usually' and not all(map(ok,q)):continue
                    total+=1
                    target=[g[:3] for g in q] if label=='firsttwo' else q
                    occ=list(foo(target,cand,actual));totalhits+=len(occ)
                    found+=bool(occ);homes+=any(z[0][0].scan==s for z in occ)
                    for z in occ:
                        rows0.append(dict(finish=actual,type=label,src=s,kind=k,source=nums(q),**describe(z)))
            sum0.append(dict(finish=actual,type=label,total=total,found=found,hits=totalhits,local=homes))
    c.save(d/'broad.tsv',rows0);c.save(d/'broadcount.tsv',sum0)
    # Check every order and target location on the page even when first two positions are retained with any closing sign.
    cand=potentials(3,0)
    for s,k in cap:
        if s!=136 or k!='label':continue
        gs=cap[s,k]
        avail=[g for g in gs if len(g)>=3 and clean(g)]
        for t in permutations(avail,3):
            for z in foo(t,cand):
                if z[0][0].scan==s:modes.append(dict(source=nums(t),caps=spell(t),all=len(avail),curls=int(all(map(ok,t))),**describe(z)))
    c.save(d/'loose.tsv',modes)
    # Count matches if an editor is allowed to insert arbitrary breaks, keeping only the starts.
    seq=[('G87','G3'),('G54','G2'),('G64','G57','G63')]
    free=[]
    for s in sorted(p):
        for row,st,g in rows(s,'index'):
            rowm=sum(g,[])
            for i in range(len(rowm)-6):
                if key(rowm[i:i+2])!=seq[0]:continue
                for l,q in product(range(2,9),repeat=2):
                    one=rowm[i:i+l];two=rowm[i+l:i+l+q];three=rowm[i+l+q:i+l+q+3]
                    if key(two[:2])==seq[1] and key(three)==seq[2] and clean(one+two+three):
                        free.append(dict(**describe([one,two,three]),full=int(len(one)==len(two)==5 and key(one[2:])==key(two[2:])==extra)))
    c.save(d/'uncut.tsv',free)
def depth():
    q=next(m for m in cap[136,'label'] if m[0].ink==136033001)
    A=('G87','G3');B=('G54','G2');C=('G64','G57','G63')
    hit=[];tot=Counter()
    for s in sorted(p):
        for r,state,gg in rows(s,'index'):
            for i in range(len(gg)-1):
                a,b=gg[i:i+2];u=key(a);v=key(b)
                if not clean(a+b):continue
                if u[:2]==A and v[:2]==B:
                    w=gg[i+2] if i+2<len(gg) and clean(b+gg[i+2]) else []
                    hit.append(dict(**describe([a,b]),next=fmt(w),next_ink=addr(w),common=int(u[2:]==v[2:]==extra)))
    c.save(d/'two.tsv',hit)
def sources():
    for corpus in ['early','late','pools']:
        o=d/corpus
        hits=list(c.rows(o/'whole.tsv'));summ=[];example=[]
        for mode in ('index','trial'):
            cnt=defaultdict(Counter)
            for x in hits:
                if x['mode']!=mode:continue
                cnt[x['upper']+x['lower'],x['first']][x['copies']]+=1
            for i,j in product(range(2),repeat=2):
                pat=str(i)+str(j)
                q=[g for t,a,b,g,h,x,z in events({s for s in p if band(s)==corpus},mode) if t=='wrap' and min(len(g),len(h))>=2 and x==i and j==z]
                tts=[cnt[pat,str(g[0].ink)] for g in q]
                summ.append(dict(mode=mode,top=i,bottom=j,n=len(q),matched=sum(bool(c0) for c0 in tts),none=sum(set(c0)=={'0'} for c0 in tts),one=sum(set(c0)=={'1'} for c0 in tts),both=sum('0' in c0 and '1' in c0 for c0 in tts),two=sum('2' in c0 for c0 in tts)))
            co=Counter((t,int(a[-1].base==y),int(b[0].base==y)) for t,a,b in pairs({s for s in p if band(s)==corpus},mode) if clean(a) and clean(b))
            for (t,x,z),n in sorted(co.items()):example.append(dict(mode=mode,place=t,top=x,bottom=z,n=n))
        c.save(o/'sources.tsv',summ);c.save(o/'all.tsv',example)
neighbours();depth();sources()

"""Do endings of inscriptions distinguish the conduits within pages?"""
from contrast import *
from math import comb
from fractions import Fraction
spout=('G87','G63','G87','G54')
def commission(pp,cp):
    seen={int(r['run']):r for r in rows(D/'captions.tsv')}
    vessel={int(r['run']):r['vessel'] for r in rows(HERE/'vessels/inscriptions.tsv') if r['run']}
    stream={u[0].word:code(u) for u in cp[151]}
    target=[E,arch,('G5',)+short[1:],E]
    controls=[];detail=[];figures=[];other=[];roots=[];totals=[];snippets=[]
    for mode in ('index','trial'):
        for s,ll in pp.items():
            for l in ll:
                U=list(units([l],mode))
                z=[code(u) if ok(u) else () for u in U]
                for i,(g,q) in enumerate(zip(U,z)):
                    if len(q)<3:continue
                    r=seen.get(g[0].word,{})
                    if mode=='index' and (r or g[0].kind=='label' or g[0].word in vessel):
                        c=r.get('object1','')
                        setting=c if c in ('pipe','person','bath') and r.get('object2')==c else ''
                        for end in ('end','start'):
                            w=q[-4:] if end=='end' else q[:4]
                            three=q[-3:] if end=='end' else q[:3]
                            if three==spout[1:] or (len(w)==4 and sum(a!=b for a,b in zip(w,spout))<=1):
                                detail.append(dict(setting=setting,one=c,two=r.get('object2',''),vessel=vessel.get(g[0].word,''),side=end,
                                    four=int(w==spout),three=int(three==spout[1:]),**loc(g)))
                        if setting and len(q)>=4:figures.append((g,q,setting=='pipe'))
                    if q==spout:
                        close=z[max(0,i-5):i]+z[i+1:i+6]
                        other.append(dict(mode=mode,drain=int('drain' in choose(s,height(l))),shower=int('shower' in choose(s,height(l))),
                            bath=int(themes['bath'] in close),water=int(themes['water'] in close),cup=int(E in close),
                            arch=int(arch in close),pair=int(any(a==arch and unraised(b)==short for a,b in zip(z,z[1:]))),**loc(g)))
                    if z[i:i+4] in (target,[target[0],target[2],target[1],target[3]]) or [unraised(x) for x in z[i:i+4]] in ([E,arch,short,E],[E,short,arch,E]):
                        controls.append(dict(mode=mode,order='given' if z[i+1]==arch else 'swapped',**loc(sum(U[i:i+4],[]))))
    for n,side in product((3,4),('start','end')):
        alln=Counter();pipes=Counter();seqs=defaultdict(list)
        for g,q,p in figures:
            s=g[0].scan;alln[s]+=1;pipes[s]+=p;w=q[-n:] if side=='end' else q[:n]
            seqs[w].append((s,p,g[0].word))
        for w,v in seqs.items():
            if len(v)<2:continue
            groups=Counter(s for s,p,i in v)
            num=den=1
            for s,k in groups.items():
                num*=comb(pipes[s],k);den*=comb(alln[s],k)
            totals.append(dict(length=n,side=side,pattern=string(w),runs=len(v),pages=len(groups),all_pipe=int(all(p for s,p,i in v)),
                prob_all=num/den,matched=string(str(i) for s,p,i in v),available=' / '.join(f'{s} {k} {pipes[s]} {alln[s]}' for s,k in groups.items())))
    for w,q in stream.items():
        for p in (0,1):
            x=('G1',)*p+q
            for name in ('given','swapped'):
                z=sum((target if name=='given' else [target[0],target[2],target[1],target[3]]),())
                snippets.append(dict(run=w,prefix=p,order=name,occurs=int(any(z[i:i+len(x)]==x for i in range(len(z)-len(x)+1)))))
    dr=plants();h=herbal(pp,dr)
    props={r['property']:r for r in rows(HERE/'properties.tsv')}
    props_used=('water','wine','vinegar','bath','water habitat')
    for k,ll in h.items():
        r=dr[k]
        hits=[u for u in units(ll) if code(u)==spout and ok(u)]
        roots.append(dict(id=k,number=r.get('plant',''),matches=len(hits),**{t:props[t].get(str(r.get('plant')),'unknown') for t in props_used},
                          first=string(str(u[0].ink) for u in hits)))
    put('spout',detail);put('spout-ends',totals);put('spout-ink',other);put('spout-plants',roots)
    put('framed',controls);put('spout-tests',snippets)
    # Include the observed page allocation. For a family of candidate endings,
    # use inclusion-exclusion over qualifying (possibly nested) run sets.
    unions=[];exact=[]
    for minruns in (4,5):
        tests={tuple(map(int,r['matched'].split())) for r in totals if r['runs']>=minruns and r['pages']>=2 and r['prob_all']>0}
        rate=Fraction(0)
        for size in range(1,len(tests)+1):
            for pool in combinations(sorted(tests),size):
                by_page=Counter(k//100000 for k in set().union(*pool))
                prob=Fraction(1)
                for s,cnt in by_page.items():prob*=Fraction(comb(pipes[s],cnt),comb(alln[s],cnt))
                rate+=prob*(-1)**(size+1)
        unions.append(dict(minimum=minruns,eligible=len(tests),fraction=str(rate),rate=float(rate)))
    for correction in ('book','open'):
        for s,groups in cp.items():
            for u in groups:
                w=code(u)
                if correction=='open':
                    w=tuple({151106002:'G57',149102002:'G57',151101003:'G296'}.get(m.ink,a) for m,a in zip(u,w))
                if w[-3:]!=spout[-3:] or not ok(u):continue
                v=seen[u[0].word]
                exact.append(dict(reading=correction,one=v['object1'],two=v['object2'],four=int(w[-4:]==spout),tested=string(w),**loc(u)))
    put('spout-family',unions);put('spout-rivals',exact)
if __name__=='__main__':
    pp=pages()
    commission(pp,caption_list(pp))

"""Pounding, the Irish date, and the ingredient order of the compound syrup."""
from coil import *
def phrases(ll,mode,skip):
    out=defaultdict(list)
    for l in ll:
        U=list(units([l],mode))
        for i in range(len(U)-1-skip):
            u,v=U[i],U[i+1+skip]
            seg=sum(U[i:i+2+skip],[])
            if len(u)>=2 and len(v)>=2 and clean(seg):out[word(u),word(v)].append(seg)
    return out
def mortar(h,t):
    near=pairs.selector(h)['H029'][:20]
    out=[];regions=[];repeated=[]
    for mode in ['index','trial']:
        by={p:phrases(v,mode,0) for p,v in t.items()}
        long={p:phrases(v,mode,1) for p,v in h.items()}
        reach=Counter(q for p in h for q in set(by[p])|set(long[p]))
        common=Counter(q for p in ['H010','H089','H121'] for q in by[p])
        def test(q):return ' / '.join(map(string,q))
        shared=sorted((q for q in common if common[q]>=2),key=lambda q:(reach[q],-sum(map(len,q)),q))
        for q in shared:
            repeated.append(dict(mode=mode,description='mortar',code=test(q),number=common[q],where=' '.join(k for k in ['H010','H089','H121'] if q in by[k]),
                pages=reach[q],predicted=int(q==shared[0]),passed=int(q in long['H029']),ink=' / '.join(addr(u) for k in ['H010','H089','H121'] for u in by[k].get(q,[]))))
        for k in h:
            if k=='H089':continue
            for typ,qset in [('mortar',set(by['H089'])&set(long[k])),('month',set(by['H089'])&set(by[k]))]:
                q=min(qset,key=lambda q:(reach[q],-sum(map(len,q)),q),default=None)
                out.append(dict(mode=mode,test=typ,place=k,near_eryngo=int(k in near),count=len(qset),minimum=reach[q] if q else '',best=test(q) if q else '',
                    ink_poppy=' / '.join(map(addr,by['H089'][q])) if q else '',ink_other=' / '.join(map(addr,(long if typ=='mortar' else by)[k][q])) if q else ''))
        for s in signs:
            commonpairs=set(by['H089'])&set(by['H003'])
            eligible=set(by['H089'])&by[s].keys()
            regions.append(dict(mode=mode,sign=s,poppy_lily=len(commonpairs),poppy_sign=len(eligible),all_three=len(eligible&commonpairs),
                shared=' | '.join(test(q) for q in sorted(eligible&commonpairs))))
        for q in by['H089'].keys()&by['H003'].keys():
            repeated.append(dict(mode=mode,description='month',code=test(q),number=2,where='H089 H003',pages=reach[q],predicted=1,
                passed=int(any(q in by[s] for s in ['Cancer','Leo'])),ink=' / '.join(addr(u) for k in ['H089','H003'] for u in by[k][q])))
    def repeated_phrases(ll):
        return {word(u) for l in ll for i in range(len(l)-3) for n in range(4,len(l)-i+1) if clean(u:=l[i:i+n])}
    both=repeated_phrases(t['H089']) & repeated_phrases(t['H003'])
    for s in signs:
        hits=both&repeated_phrases(t[s])
        regions.append(dict(mode='line',sign=s,poppy_lily=len(both),poppy_sign=len(repeated_phrases(t['H089'])&repeated_phrases(t[s])),
            all_three=len(hits),shared=' | '.join(string(q) for q in sorted(hits))))
    put('remedies',out);put('month',regions)
    put('forecast',repeated,'mode description code number where pages predicted passed ink'.split())
def syrup(pp,h,t):
    views=h.copy()
    for r in rows(HERE/'contexts.tsv'):
        if r['drawings'].startswith('F'):
            w=set(map(int,r['words'].split()))
            views[r['context']]=select(pp[int(r['scan'])],lambda m:m.word in w and m.kind=='line')
    for r in rows(HERE/'labels/register.tsv'):
        if r['id'] in ['F009','F121','F133','F144','F153','F162','F165']:
            ws=set(map(int,r['words'].split()))
            views[r['id']]=select(pp[int(r['scan'])],lambda m:m.word in ws)
    res=[]; detail=[]; nexts=[]; alternatives=[]
    L=('G87','G13.2')
    for mode in ['index','trial']:
        categories=Counter()
        for k,ll in views.items():
            n=Counter()
            for l in ll:
                U=list(units([l],mode))
                Q=[word(u) for u in U]
                for i,u in enumerate(U):
                    if not clean(u):continue
                    a=Q[i]
                    if k.startswith('H') and len(a)==4:categories[k,a]+=1
                    for typ,q in [('repeat',A),('fern1',terms['upper']),('fern2',terms['triangle']),('liquorice1',C),('liquorice2',L)]:
                        if a!=q:continue
                        n[typ]+=1
                        detail.append(dict(mode=mode,test=typ,left=side(U,i-1),right=side(U,i+1),**coord(k,u,'tips')))
                    if a!=A or Q[i+1:i+2]!=[A] or not clean(U[i+1]):continue
                    n['twice']+=1
                    if Q[i+2:i+3] and Q[i+2] in (terms['upper'],terms['triangle']):
                        n['third']+=1
                        if Q[i+3:i+4] and Q[i+3] in [C,L]:n['fourth']+=1
                    after=U[i+4:i+16]
                    dense=Counter(pair for w in after if clean(w) for pair in set(zip(word(w),word(w)[1:])))
                    copies=Counter(word(w) for w in after if clean(w))
                    nexts.append(dict(mode=mode,place=k,first=u[0].ink,previous2=side(U,i-2),previous1=side(U,i-1),
                        middle=' / '.join(map(string,Q[i+2:i+4])),following=' / '.join(map(string,Q[i+4:i+16])),
                        triple=int(len(after)>=4 and Q[i+5]==Q[i+6]==Q[i+7]),whole=' / '.join(string(x) for x,v in copies.items() if v>=3),
                        fragments=' / '.join(string(x) for x,v in sorted(dense.items()) if v>=3),ink=addr(sum(after,[]))))
            res.append(dict(mode=mode,place=k,positions=sum(map(len,ll)),**{t:n[t] for t in ['repeat','twice','third','fourth','fern1','fern2','liquorice1','liquorice2']}))
        for q in sorted({q for k,q in categories}):
            places=[k for k in h if (k,q) in categories]
            alternatives.append(dict(mode=mode,form=string(q),pages=len(places),fern='H080' in places,where=' '.join(places)))
    put('syrup',res);put('next',nexts);put('dose',detail);put('fern',alternatives)
if __name__=='__main__':
    pp=pages()
    h,t,*_=data()
    mortar(h,t);syrup(pp,h,t)

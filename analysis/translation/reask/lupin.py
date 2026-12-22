"""Test the proposed lupin in two-ingredient contexts. Count each starred interval once."""
from choices import *
def ingredient(pp):
    seen=[];scores=[];matches=[]
    hp=herbal(pp,plants())
    worm=('G3','G2','G87','G64','G75')
    juice=('G5','G296','G75')
    candidates=[('G64','G13.2'),('G64','G13.1'),mid]
    for mode in ('index','trial'):
        sources={}
        used=set()
        for id,ll in hp.items():
            ids=tuple(l[0].ink for l in ll)
            if ids in used:continue
            used.add(ids)
            sources[id]=list(units(ll,mode))
        assert len(sources)==129
        terms={k:Counter(code(u) for u in w if ok(u)) for k,w in sources.items()}
        common={q for q in set(terms['H070'])&set(terms['H132']) if len(q)>=3}
        for q in sorted(common|{worm,juice,*candidates}):
            seen.append(dict(mode=mode,term=string(q),panels=sum(q in t for t in terms.values()),
                             lupin=terms['H070'][q],wormwood=terms['H132'][q],in_both=int(q in common)))
        entries=defaultdict(list)
        intervals_at=intervals()
        for s,w,q in groups(pp,mode):
            for u in w:
                at=intervals_at.get((s,u[0].line))
                if at:entries[at].append(u)
        tests={b:(w,[code(u) if ok(u) else () for u in w]) for b,w in entries.items()}
        for name in ['H070','H132']:
            w=sources[name];tests[name]=(w,[code(u) if ok(u) else () for u in w])
        for partner in sorted(common|{worm}):
            for drink in [False,True] if partner==worm else [False]:
                side=[juice,partner] if drink else [partner]
                for a in candidates:
                    for rev in [False,True]:
                        first,second=(side,[a]) if rev else ([a],side)
                        hit=set();direct=set()
                        for sample,(w,q) in tests.items():
                            for i,k in enumerate(q):
                                if k!=first[0] or q[i:i+len(first)]!=first:continue
                                for gap in (0,1,2):
                                    j=i+len(first)+gap;end=j+len(second)
                                    if q[j:end]!=second or not all(q[i:end]):continue
                                    hit.add(sample)
                                    if not gap:direct.add(sample)
                                    matches.append(dict(mode=mode,sample=sample,first=string(first[0]),partner=string(partner),
                                             juice=int(drink),reverse=int(rev),gap=gap,**locations(w[i:end])))
                        scores.append(dict(mode=mode,plant=string(a),partner=string(partner),juice=int(drink),reverse=int(rev),
                           panels=sum(partner in t for t in terms.values()),entries=len(entries),
                           first_sites=sum(tests[x][1].count(a) for x in entries),
                           other_sites=sum(tests[x][1].count(partner) for x in entries),
                           eligible=sum(a in tests[x][1] and partner in tests[x][1] for x in entries),
                           direct=len(direct&entries.keys()),near=len(hit&entries.keys()),lupin=int('H070' in hit),wormwood=int('H132' in hit)))
    store('lupin-terms',seen);store('lupin-scores',scores)
    store('lupin-ink',matches,['mode','sample','first','partner','juice','reverse','gap','lines','scan','row','kind','ink','box','actual','expanded','words','tentative'])
if __name__=='__main__':ingredient(pages())

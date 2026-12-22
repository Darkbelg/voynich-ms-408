"""Implement the short seasonal clause tests in harvest-plan.md."""
from captions import *
from itertools import combinations
targets=['H108','H029','H086']
controls='H054 H115 H059 H123 H093 F231 H049 H122 H055 H046 H004 H040 H132 H126 H119 H094'.split()
def choose(ll,mode,strict):
    c=defaultdict(list)
    for l in ll:
        for i,m in enumerate(l):
            if mode!='row' and i and not (m.before if mode=='index' else l[i-1].trial!='none'):continue
            for j in range(i,len(l)):
                if not l[j].certain:break
                if mode=='row':
                    if j-i+1<4:continue
                    if j-i+1>6:break
                else:
                    if j<len(l)-1 and not (l[j].after if mode=='index' else l[j].trial!='none'):continue
                if j-i+1>=3:c[seq(l[i:j+1],strict)].append((m.line,i,j+1,l[i:j+1]))
                if mode!='row':break
    return c
def repeated(oc):
    return any(a[0]!=b[0] or a[2]<=b[1] for a,b in combinations(oc,2))
def pair(p,q):
    return [(addr(x[3]),addr(y[3])) for x in p for y in q if x[0]==y[0] and 0<=y[1]-x[2]<=12]
def run():
    pp=pages()
    h=herbal(pp,plants())
    herb={k:[l for l in h[k] if l and l[0].kind=='line'] for k in h_context()}
    herb['F231']=[l for l in pp[181] if l and l[0].ink==181119001]
    assert len(herb['F231'])==1
    common=[];checks=[];combos=[];heads=[]
    for strict,mode in product((1,0),('index','trial','row')):
        options=dict(strict=strict,mode=mode)
        if strict and mode!='row':
            for k in targets:
                for i,u in enumerate(list(units(herb[k],mode))[:3],1):
                    heads.append(dict(mode=mode,page=k,rank=i,codes=' '.join(seq(u)),ink=addr(u),box=boxes(u)))
        inv={k:choose(ll,mode,strict) for k,ll in herb.items()}
        a,b,d=[inv[k] for k in targets]
        two=set(a)&set(b)
        three=two&set(d)
        phase={q for q in two if repeated(a[q]) and repeated(b[q])}
        report={q for q in three | phase}
        checks.append(dict(**options,both=len(two),three=len(three),repeated_both=len(phase),
                           repeated_with_third=len(phase&three),six=sum(len(q)>=6 for q in three)))
        for q in sorted(report):
            oc={k:inv[k].get(q,[]) for k in inv}
            common.append(dict(**options,query=' '.join(q),repeat2=int(q in phase),shared3=int(q in three),
                               panels=sum(bool(v) for k,v in oc.items() if k!='F231'),
                               **{k:len(oc[k]) for k in targets+controls},
                               evidence=' | '.join(k+' '+' / '.join(addr(x[3]) for x in oc[k]) for k in targets+controls if oc[k])))
        for p,q in product(sorted(three),sorted(phase&three)):
            if p==q:continue
            hits={k:pair(v.get(p,[]),v.get(q,[])) for k,v in inv.items()}
            if not all(hits[k] for k in targets):continue
            combos.append(dict(**options,first=' '.join(p),second=' '.join(q),
                               hits=' / '.join(k+' '+str(v) for k,v in hits.items() if v)))
    output('openings',heads)
    output('harvest-counts',checks)
    output('harvest',common)
    output('clauses',combos,'strict mode first second hits'.split())
if __name__=='__main__':run()

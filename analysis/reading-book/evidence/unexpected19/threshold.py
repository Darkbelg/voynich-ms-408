"""Exploratory follow-up after the 15px test at 166001005."""
from test import *
a=next(x for x in examples if x.ink==166001005)
k=a.ctx[0][:1],a.ctx[1][:3]
assert k==((('G87',False),),(('G296',True),('G296',False),('G87',False)))
def gaps(a):
    u,i=a.segdata
    return tuple(u[j+1].box[0]-u[j].box[2] for j in range(i-1,i+3))
g=[b for b in raw[('G87',),('G296','G296','G87')] if b.leaf!=a.leaf]
results=[]
for t in ('none','book',10,15,16,17,20,25):
    def rule(b):
        if t=='none':return ()
        if t=='book':return (b.ctx[0][:1],b.ctx[1][:3])
        return tuple(v>=t for v in gaps(b))
    q=[b for b in g if rule(b)==rule(a)]
    for radius in (None,15,10,5):
        h=[b for b in q if radius is None or max(abs(x-y) for x,y in zip(dim(b),dim(a)))<=radius]
        results.append(dict(threshold=t,tolerance=radius if radius else 'all',n=len(h),leaves=len({b.leaf for b in h}),counts=ids(f'{z}:{n}' for z,n in Counter(b.val for b in h).most_common())))
write(OUT/'threshold.tsv',results)
write(OUT/'uncut.tsv',[dict(scan=b.s,folio=src[b.s]['folio'],row=b.r,ink=b.ink,box=ids(b.box),dim=ids(dim(b)),form=b.val,gaps=ids(gaps(b)),book=int((b.ctx[0][:1],b.ctx[1][:3])==k)) for b in g])
related=[b for b in raw[('G87',),('G296','G296','G87')] if b.leaf==a.leaf and (b.ctx[0][:1],b.ctx[1][:3])==k]
write(OUT/'related.tsv',[dict(scan=b.s,folio=src[b.s]['folio'],row=b.r,ink=b.ink,box=ids(b.box),dim=ids(dim(b)),form=b.val,gaps=ids(gaps(b)),tier=tier(b),local=src[b.s]['local'],yale=src[b.s]['yale']) for b in related])
for s in {b.s for b in related}:
    assert sha256(Path(src[s]['local']).read_bytes()).hexdigest()==src[s]['sha256']

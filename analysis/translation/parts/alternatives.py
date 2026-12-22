"""Exploratory follow-up. Run after test.py."""
from test import *
atlas=read(A/'herbal-index/drawings.tsv')
ferns={r['id']:r['atlas_first'] for r in atlas if r['id'].startswith('F') and any(w in r['atlas_first'].lower() for w in ('fern','polypody','spleenwort'))}
out=[]
for k,v in sorted(ferns.items()):
    candidates=[r for r in read(D/'labels.tsv') if r['query']=='six' and (r['object']==k or r['alt']==k)]
    for h in candidates or [{}]:
        out.append(dict(id=k,old_rank=v,development=int(k in ('F126','F231')),role=('first' if h.get('object')==k else 'second' if h else 'none'),
                        placement=h.get('assigned',''),eligible=h.get('eligible','') if h.get('object')==k else '',hit=h.get('hit',''),scan=h.get('scan',''),ink=h.get('ink',''),box=h.get('box',''),actual=h.get('actual',''),local=h.get('local',''),yale=h.get('yale','')))
table(D/'fern-comparisons.tsv',out)
# After a prefix of five. Compare what happens to the last sign as it changes, and whether a pointed descent intervenes.
examples=[]; counts=Counter()
for r in rows:
    for i in range(len(r.m)-4):
        if r.base[i:i+5]!=X[:5] or not ok(r,i,i+5): continue
        lead='pointed' if i>0 and r.base[i-1]=='G1' else 'other'
        f=r.base[i+5] if i+5<len(r.m) else 'end'
        after=r.base[i+6:i+10]==Y
        n=5 if f=='end' else 10 if after else 6
        cut=lambda split,j: any(a==j for a,b in split)
        pattern='before' if cut(r.groups,i+5) else 'after' if cut(r.groups,i+6) else 'inside or end'
        trial='before' if cut(r.trial,i+5) else 'after' if cut(r.trial,i+6) else 'inside or end'
        counts[lead,f,after,pattern,trial]+=1
        examples.append(dict(lead=lead,sixth=f,two_slants_next=int(after),first_indexed_cut=pattern,first_trial_cut=trial,**info(r,i,i+n)))
table(D/'fifths.tsv',examples)
table(D/'cuts.tsv',[dict(lead=lead,sixth=f,two_slants_next=int(af),first_indexed_cut=pat,first_trial_cut=tr,n=n) for (lead,f,af,pat,tr),n in sorted(counts.items())])
# Can the shape found on f106r stand alone? Is it usually part of something longer?
units={'five':X[:5],'point+five':('G1',)+X[:5],'hook+four':('G63',)+Y,'lobes+four':('G64',)+Y,'hook':('G63',),'lobes':('G64',)}
table(D/'rival-units.tsv',[dict(name=k,pattern=slug(t),total=sum(1 for r in rows for i,j in (r.groups if mode=='groups' else r.trial) if ok(r,i,j) and r.base[i:j]==t),
            mode=mode) for k,t in units.items() for mode in ('groups','trial')])
print('Earlier fern comparisons:',len(ferns),len({x['id'] for x in out if x['eligible']=='1' and not x['development']}),'other close and resolved')

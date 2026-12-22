"""Recheck decisions flagged by the readers. Preserve the locked fit."""
from challenge import *
from study import rows as eligible_rows
from score import choices, ps, dots, assigned, summarise, short, g
from collections import Counter
import hashlib

# Check the locked nominations independently. Only full triples enter a window.
def strict_inside(pg,form):
    hits=Counter()
    for r,y in eligible_rows(pg,assigned):
        if y:
            group=code(r.m,form=='forms')[1:12]
            hits.update({group[i:i+3] for i in range(len(group)-2) if '?' not in group[i:i+3]})
    return min(hits,key=lambda k:(-hits[k],k))
for form in choices:
    k=strict_inside({n:ps[n] for n in DEV},form)
    assert list(k)==choices[form]['inside']
    for r,y in eligible_rows(ps,assigned):
        s=code(r.m,form=='forms')[1:12]
        assert (k in candidates(r,'inside',form=='forms'))==any(s[i:i+3]==k for i in range(len(s)-2))

sure=defaultdict(set);uncertain=defaultdict(set)
for f in ROOT.glob('readers/context-*.tsv'):
    for x in read(f):
        n=int(x['scan']);i=int(x['row'])
        if not i:
            assert int(x['note'])==len(ps[n])
        else:(sure if x['sure']=='yes' else uncertain)[n].add(i)
ctx=[(r,y) for r,y in eligible_rows({n:ps[n] for n in sure},sure) if r.i not in uncertain[r.n]]
save(OUT/'certain.tsv',[summarise(ctx,k,f) for k,f in [('star',lambda r:r.i in assigned[r.n]),('short',short),('first',g)]])
# Post-hoc comparisons, including possible pooling artefacts.
internal=[];strata=[]
for title,ns in [('fit',DEV),('held',TEST)]:
    group=eligible_rows({n:ps[n] for n in ns},assigned)
    for h in (True,False):
        strata.append(dict(sample=title,short=h,**summarise([(r,y) for r,y in group if short(r)==h],'first',g)))
save(OUT/'strata.tsv',strata)
for title,ns in [('early',EARLY),('other',OTHER),('late',TEST)]:
    data=sorted_rows(ns)
    for restart in [True,False]:
        sample=[r for pg in data.values() for r in eligible(pg) if r.restart==restart]
        for kind,cases in [('all',sample),('no_initial',[r for r in sample if r.m[0].code!='G7'])]:
            fixed=[r for r in cases if len(r.m)>=30]
            internal.append(dict(section=title,restart=restart,subset=kind,
                rows=len(cases),internal=sum('G7' in code(r.m)[5:-5] for r in cases),long=len(fixed),
                positions7_30=sum('G7' in code(r.m)[6:30] for r in fixed),
                before_end=sum(any(m.code=='G7' and m.box[2]<r.prev.right for m in r.m[6:30]) for r in fixed)))
save(OUT/'interior.tsv',internal)
manifest={int(r['order']):r for r in read(ROOT.parent/'grounding/sources.tsv')}
refs=[]
for n in sorted(set(DEV+TEST+OTHER+EARLY+[202,203])):
    src=manifest[n].copy()
    f=ROOT/src['file']
    assert f.exists() and FACES[n]['sha256']==src['sha256'] and f.stat().st_size==int(src['bytes'])
    if n in DEV+TEST+OTHER or n in (202,203,91,82):assert hashlib.file_digest(f.open('rb'),'sha256').hexdigest()==src['sha256']
    refs.append(src)
save(ROOT/'sources.tsv',refs)
print('checked',len(refs),'source records')

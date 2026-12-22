"""Cross-check candidate unit against the remaining degrees and all other contexts."""
from calendar_sets import *
assert sha(HERE/'degree.md')==(HERE/'degree.sha256').read_text().split()[0]
n15=('G63','G57','G63')
unit=('G57','G8','G8','G9')
pairs={'Aries':(19,'Libra'),'Taurus':(3,'Scorpio'),'Pisces':(28,'Virgo'),'Libra':(21,'Aries'),
       'Virgo':(15,'Pisces'),'Cancer':(15,'Capricorn')}
book,words,loc=load_rings()
def run(mode,r):
    return sorted(r.groups if mode=='book' else r.trial)
out=[];coverage=[]
for mode in ('book','trial'):
    labels=defaultdict(set)
    for r in book:
        for i,j in run(mode,r):
            if ok(r,i,j):labels[r.strict[i:j]].add(r.sign)
    for r in book:
        cuts=run(mode,r)
        for ix,(i,j) in enumerate(cuts):
            if not ok(r,i,j) or r.strict[i:j]!=unit:continue
            val,opp=pairs.get(r.sign,('',''))
            x,y=cuts[ix-1]
            prev=r.strict[x:y] if i==y and ok(r,x,y) else ()
            out.append(dict(mode=mode,**evidence((r,i,j),words,loc),value=val,opposite=opp,preceding=slug(prev),
                      preceding_ink=' '.join(str(m[0]) for m in r.m[x:y]) if prev else '',
                      preceding_signs=names(labels[prev]),opposite_match=int(opp in labels[prev]) if opp else ''))
    for s in order:
        rr=[v for v in out if v['sign']==s and v['mode']==mode]
        coverage.append(dict(mode=mode,sign=s,predicted=pairs.get(s,('',''))[0],
            slots=sum(len(run(mode,r)) for r in book if r.sign==s),units=len(rr),preceding_known=sum(bool(v['preceding']) for v in rr),
            matches=sum(bool(v['opposite_match']) for v in rr)))
table(HERE/'degrees.tsv',out)
table(HERE/'coverage.tsv',coverage)
adj=[];joint=[];t=n15+unit
for r in load(True):
    for (i,j),w in r.groups.items():
        if not ok(r,i,j) or r.strict[i:j]!=n15:continue
        n=next((k for a,k in r.groups if a==j),None)
        adj.append(dict(scan=r.s,domain=r.d,word=w,next=r.groups.get((j,n),''),codes=slug(r.strict[j:n]) if n else '',valid=int(bool(n and ok(r,j,n)))))
    for i,j in windows(r,[7]):
        if not ok(r,i,j) or r.strict[i:j]!=t:continue
        joint.append(dict(scan=r.s,domain=r.d,row=r.n,kind=r.k,ink=' '.join(str(m[0]) for m in r.m[i:j]),
            box=','.join(map(str,bbox(r.m[i:j]))),book_pair=int((i,i+3) in r.groups and (i+3,j) in r.groups),
            trial_pair=int((i,i+3) in r.trial and (i+3,j) in r.trial),book_run=int((i,j) in r.groups)))
table(HERE/'followers.tsv',adj)
table(HERE/'joint.tsv',joint)
print(Counter(d['codes'] for d in adj if d['valid']).most_common(10))
print(Counter((d['domain'],d['book_pair']) for d in joint))
extra=[]
for d in read(A.parent/'index.csv',','):
    if int(d['order']) in {row['scan'] for row in joint}:
        assert sha(A.parent/d['file'])==d['sha256']
        extra.append(dict(path='../../../'+d['file'],source=d['yale_original_url'],institution='Yale University Library',
                    version=d['image_id'],retrieval='unknown',sha256=d['sha256']))
table(HERE/'joint-sources.tsv',extra)

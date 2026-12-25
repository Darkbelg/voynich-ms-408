"""Re-estimate G75 from other leaves, holding the last sign fixed."""
from edge import *
import csv
stem='G87 G3 G296 G87 G54'
records=[];summary=[];ct=[]
for mode in ('index','trial'):
    targets={r['base'] for r in csv.DictReader(open(d/'corners.tsv'),delimiter='\t') if r['mode']==mode}|{stem}
    rows=[]
    for s in sorted(j.p):
        for row,state,groups in j.rows(s,mode):
            for i,g in enumerate(groups):
                if not j.clean(g):continue
                k=j.key(g)
                t=int(k[0]=='G1');y=int(k[-1]=='G75')
                base=fmt(k[t:len(k)-y])
                if base in targets:
                    rows.append((s,f.block[s],g[0].ink,base,base.split()[-1],t,y))
    # Count endings of the competing groups, by last sign.
    for e in sorted(set(r[4] for r in rows)):
        for y in (0,1):
            q={r[3] for r in rows if r[4]==e and r[3]!=stem}
            q={w for w in q if any(a[3]==w and a[5]==0 and a[6]==1 for a in rows)==bool(y)}
            if q:ct.append(dict(mode=mode,end=e,curl=y,n=len(q),both=sum(any(a[3]==w and a[5]==1 and a[6]==1 for a in rows) for w in q)))
    for s,block,ink,base,end,t,y in rows:
        if not t:continue
        ref=[a for a in rows if a[1]!=block and a[3]==base and not a[5]]
        same=[a for a in rows if a[1]!=block and a[4]==end and a[3] not in (base,stem)]
        others=[a for a in same if a[5]]
        bare=[a for a in same if not a[5]]
        if not (others and bare and ref):continue
        def mu(v):return sum(r[6] for r in v)/len(v)
        val=(sum(r[6] for r in ref)+mu(others))/(len(ref)+1)
        records.append(dict(mode=mode,group='f48' if base==stem else 'other',ink=ink,base=base,end=end,actual=y,training=len(ref),positives=sum(r[6] for r in ref),own=val,plain=mu(bare),head=mu(others)))
    for group in ('f48','other'):
        for end in ['*',*sorted(set(a['end'] for a in records if a['mode']==mode and a['group']==group))]:
            vs=[a for a in records if a['mode']==mode and a['group']==group and end in ('*',a['end'])]
            def errors(key):
                return round(sum((t['actual']-t[key])**2 for t in vs)/len(vs),6)
            summary.append(dict(mode=mode,group=group,end=end,bases=len(set(r['base'] for r in vs)),runs=len(vs),yes=sum(r['actual'] for r in vs),**{k:errors(k) for k in ('own','plain','head')}))
c.save(d/'last.tsv',ct)
c.save(d/'transfers.tsv',records)
c.save(d/'errors.tsv',summary)

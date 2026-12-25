"""Cross-leaf prediction for all prefixed instances with observed unprefixed evidence."""
from edge import *
from statistics import mean
stem=('G87','G3','G296','G87','G54')
pred=[];result=[];by=[]
for mode,keep in [('index',False),('trial',False),('index',True)]:
    rows=[]; bybase=defaultdict(list); byend=defaultdict(list)
    for s in sorted(j.p):
        for row,state,groups in j.rows(s,mode):
            for g in groups:
                if not j.clean(g):continue
                k=j.key(g,keep)
                t=int(k[0]=='G1');y=int(k[-1]=='G75')
                base=k[t:len(k)-y];broad=j.key(g)[t:len(k)-y]
                if len(base)<5 or base[0]=='G1' or base[-1]=='G75' or broad==stem:continue
                a=(s,f.block[s],g[0].ink,base,base[-1],t,y)
                if t:
                    rows.append(a);byend[a[4]].append(a)
                else:bybase[base].append(a)
    out=[]
    for s,block,ink,base,end,t,y in rows:
        ref=[a for a in bybase[base] if a[1]!=block]
        if not ref:continue
        others=[a for a in byend[end] if a[1]!=block and a[3]!=base]
        if not others:continue
        last=sum(a[6] for a in others)/len(others)
        pair=[a for a in others if a[3][-2:]==base[-2:]]
        def estimate(v):return (sum(a[6] for a in v)+last)/(len(v)+1)
        out.append(dict(mode=mode,tagged=int(keep),ink=ink,leaf=block,base=fmt(base),end=end,actual=y,training=len(ref),positives=sum(a[6] for a in ref),own=estimate(ref),last=last,two=estimate(pair)))
    pred+=out
    for end in ['*',*sorted(set(a['end'] for a in out))]:
        vs=[a for a in out if end in ('*',a['end'])]
        for unit in ('ink','base','leaf'):
            cases=defaultdict(list)
            for a in vs:cases[a[unit]].append(a)
            def errors(rows):return {k:mean((t['actual']-t[k])**2 for t in rows) for k in ('own','last','two')}
            scores=[errors(gg) for gg in cases.values()]
            result.append(dict(mode=mode,tagged=int(keep),end=end,unit=unit,units=len(cases),runs=len(vs),yes=sum(r['actual'] for r in vs),**{k:round(mean(u[k] for u in scores),6) for k in ('own','last','two')},wins=sum(u['own']<u['two'] for u in scores),losses=sum(u['own']>u['two'] for u in scores)))
            if end=='*' and unit!='ink':
                for u,v in cases.items():
                    a=errors(v)
                    by.append(dict(mode=mode,tagged=int(keep),unit=unit,id=u,n=len(v),yes=sum(k['actual'] for k in v),**a,saving=round((a['two']-a['own'])*len(v),6)))
c.save(d/'all-cases.tsv',pred)
c.save(d/'all-errors.tsv',result)
c.save(d/'contributions.tsv',by)

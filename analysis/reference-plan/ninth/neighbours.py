from edge import *
from itertools import product
fixed=('G87','G3','G296','G87','G54')
last=('G75','G3','G296','G296')
vals=[];totals=[];sites=[]
for mode,keep in [('index',False),('trial',False),('index',True)]:
 records=[]
 for s in sorted(j.p):
    for n,state,groups in j.rows(s,mode):
        for g,h in zip(groups,groups[1:]):
            if not (j.clean(g) and j.clean(h) and g[-1].seg==h[0].seg):continue
            u,v=j.key(g,keep),j.key(h,keep)
            if v[-1]!='G75' or len(v)<3:continue
            i=int(u[0]=='G1');t=int(u[-1]=='G75');k=int(v[-2]=='G64')
            a=u[i:len(u)-t];b=v[:len(v)-k-1]
            if len(a)<3 or len(b)<2 or a[-1]=='G75' or b[-1]=='G64':continue
            records.append(dict(scan=s,first=g[0].ink,second=h[0].ink,front=i,curl=t,lobes=k,a=fmt(a),b=fmt(b),ink=c.addr(g)+' / '+c.addr(h),boxes=c.boxes(g)+' / '+c.boxes(h),strict=j.fmt(g)+' / '+j.fmt(h)))
 for pool,scope in product([1,0],['fixed','curl-shafts','curl','any']):
    cases=defaultdict(list)
    for r in records:
        a,b=r['a'],r['b']
        if scope=='fixed' and (fmt(fixed),fmt(last))!=(a,b):continue
        if scope=='curl-shafts' and not b.startswith('G75 G3 '):continue
        if scope=='curl' and not b.startswith('G75 '):continue
        if scope=='fixed' or (scope=='any' and pool and not keep and mode=='index' and r['scan']==95):
            sites.append(dict(mode=mode,tagged=int(keep),scope=scope,pool=pool,**r))
        if f.block[r['scan']]==f.block[95]:continue
        cases[a,b,(-1 if pool else r['front'])].append(r)
    counts=Counter()
    for (a,b,i),group in cases.items():
        cell=Counter((r['curl'],r['lobes']) for r in group)
        if len(set(t for t,k in cell))<2:continue
        ab=bool(cell[0,1] and cell[1,0]);ba=bool(cell[0,0] and cell[1,1])
        kind='mixed' if ab and ba else 'loss' if ab else 'gain' if ba else 'same'
        counts[kind]+=1
        vals.append(dict(mode=mode,tagged=int(keep),pool=pool,scope=scope,a=a,b=b,front=i,kind=kind,c00=cell[0,0],c01=cell[0,1],c10=cell[1,0],c11=cell[1,1],ids=fmt([str(r['first']) for r in group])))
    totals.append(dict(mode=mode,tagged=int(keep),pool=pool,scope=scope,sites=sum(map(len,cases.values())),pairs=len(cases),vary=sum(counts.values()),**{n:counts[n] for n in ('loss','gain','same','mixed')}))
for n,v in [('neighbours',vals),('opportunities',totals),('two-lines',sites)]:c.save(d/(n+'.tsv'),v or [{'mode':'none'}])

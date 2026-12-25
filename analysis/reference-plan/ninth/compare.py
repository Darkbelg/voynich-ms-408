from edge import *
from collections import Counter
pre=('G1',);y=('G75',);stem=('G87','G3','G296','G87','G54');trio=('G63','G57','G54')
a=[];b=[];sets=[];om=[]
for mode in ('index','trial'):
    idx=defaultdict(list)
    for s in sorted(j.p):
        for row,state,groups in j.rows(s,mode):
            for i,g in enumerate(groups):
                if not j.clean(g):continue
                h=groups[i+1] if i+1<len(groups) else []
                other=bool(h and h[0].seg==g[-1].seg and j.clean(h))
                r=j.key(h) if other else ()
                w=j.key(g)
                idx[w].append(r)
                if w in (stem,pre+stem,stem+y,pre+stem+y):
                    a.append(dict(mode=mode,triangle=int(w[0]=='G1'),curl=int(w[-1]=='G75'),scan=s,line=row,first=g[0].ink,ink=c.addr(g),box=c.boxes(g),strict=j.fmt(g),after=fmt(r),next_id=h[0].ink if other else '',next_box=c.boxes(h) if other else ''))
    for t in (0,1):
        for u in (0,1):
            v=idx.get(pre*t+stem+y*u,[])
            z=Counter(v)
            b.append(dict(mode=mode,triangle=t,curl=u,occurrences=len(v),with_next=len(v)-z[()],trio=z[trio],distinct=len(set(v)-{()}),followers=' / '.join((fmt(k) or '-')+' '+str(n) for k,n in z.most_common())))
    for w in idx:
        if w[0]=='G1' or w[-1]=='G75' or len(w)<5 or w==stem:continue
        if pre+w not in idx:continue
        end=idx[pre+w];n=len(end)
        sets.append(dict(mode=mode,base=fmt(w),no_triangle=len(idx[w]),no_triangle_with_curl=len(idx.get(w+y,[])),triangle=n,bin='1' if n==1 else '2-5' if n<=5 else '6+',triangle_with_curl=len(idx.get(pre+w+y,[])),trios=end.count(trio)))
    for k in ('1','2-5','6+','all'):
        for have in [True,False]:
            g=[v for v in sets if v['mode']==mode and (v['bin']==k or k=='all') and bool(v['no_triangle_with_curl'])==have]
            om.append(dict(mode=mode,bin=k,has_curl=int(have),bases=len(g),with_both=sum(bool(v['triangle_with_curl']) for v in g),trios=sum(bool(v['trios']) for v in g)))
    for have in (True,False):
        items={w:vs for w,vs in idx.items() if len(w)>=5 and w[-1]!='G75' and w not in (stem,pre+stem) and (w+y in idx)==have}
        ct=Counter(x for vs in items.values() for x in vs if len(x)==3)
        print(mode,have,len(items),sum(bool(v.count(trio)) for v in items.values()),sum(bool(r) for vs in items.values() for r in vs),sum(ct.values()),ct[trio],ct.most_common(5))
        for w,vs in items.items():
            for r,n in Counter(x for x in vs if len(x)==3).items():
                triplets=globals().setdefault('triplets',[])
                triplets.append(dict(mode=mode,has_curl=int(have),base=fmt(w),total=len(vs),following=fmt(r),hits=n))
for name,pairs in [('target',a),('target-summary',b),('corners',sets),('corner-rates',om),('threes',triplets)]:c.save(d/(name+'.tsv'),pairs)

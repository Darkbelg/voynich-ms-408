from edge import *
data=[];counts=[];q=('G64','G57','G63')
for mode in ('index','trial'):
    cnt=defaultdict(Counter)
    for s,a in j.p.items():
        for (n,k,r),line in zip(a['lines'],f.book[s]):
            gs=list(c.units([line],mode))
            for i,g in enumerate(gs):
                if not j.clean(g) or j.key(g)[:3]!=q:continue
                if k!='line':pos=k
                elif i==0 or g[0].seg!=gs[i-1][-1].seg:pos='initial'
                elif i==len(gs)-1:pos='last'
                elif g[-1].seg!=gs[i+1][0].seg:pos='break'
                else:pos='inside'
                tail=fmt(j.key(g)[3:]) or '-'
                data.append(dict(mode=mode,scan=s,line=n,segment=g[0].seg,position=pos,first=g[0].ink,tail=tail,strict=j.fmt(g),ink=c.addr(g),box=c.boxes(g)))
                for a1 in ('all',pos):cnt[tail][a1]+=1
    fields=sorted({x for t in cnt.values() for x in t})
    for tail,q1 in sorted(cnt.items(),key=lambda z:-z[1]['all']):
        counts.append(dict(mode=mode,tail=tail,**{k:q1[k] for k in fields}))
c.save(d/'caption-cases.tsv',data)
c.save(d/'caption-counts.tsv',counts)

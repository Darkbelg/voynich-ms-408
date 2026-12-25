"""Ask whether longer endings repeat after other openings that can take a simple G75."""
from edge import *
left=('G87','G3','G296','G87','G54')
right=('G63','G57','G54')
also=[('G63','G57','G63'),('G64','G57','G63'),('G63','G57','G64')]
cases1=[]
examples=[]
for mode in ('index','trial'):
    pools=defaultdict(list)
    for s,a in j.p.items():
        for (n,k,r),line in zip(a['lines'],f.book[s]):
            gs=list(c.units([line],mode))
            for i,g in enumerate(gs):
                if not j.clean(g):continue
                h=g[:]
                for end in range(i,min(i+4,len(gs))):
                    if end!=i:
                        v=gs[end]
                        if v[0].seg!=g[0].seg or not j.clean(v):break
                        h=h+v
                    seq1=j.key(h)
                    if len(seq1)>14:break
                    following=j.key(gs[end+1]) if end+1<len(gs) and j.clean(gs[end+1]) and gs[end+1][0].seg==g[0].seg else ()
                    if seq1[:5]==left or (len(seq1)>=5 and seq1[-3:]==right):
                        examples.append(dict(mode=mode,scan=s,line=n,segment=h[0].seg,type=k,ng=end-i+1,first=h[0].ink,tail=fmt(seq1[5:]),broad=fmt(seq1),strict=j.fmt(h),after=fmt(following),ink=c.addr(h),box=c.boxes(h)))
                    if (s in (121,132)) or (len(seq1)<3):continue
                    if end==i or seq1[-3:] in [right,*also]:
                        pools[seq1].append((s,g[0].ink,k,end-i+1,fmt(following),c.addr(h),c.boxes(h)))
    for suffix in [right,*also]:
        for val,locs in pools.items():
            if val[-3:]!=suffix or len(val)<5:continue
            base=val[:-3]
            shorter=pools.get(base+('G75',),[])
            separate=pools.get(base,[])
            v=len([e for e in separate if e[4]==fmt(suffix)])
            for s,i,k,n,after,addr,box in locs:
                cases1.append(dict(mode=mode,suffix=fmt(suffix),base=fmt(base),length=len(base),long=len(locs),simple=len(shorter),bare=len(separate),separate=v,scan=s,first=i,kind=k,ng=n,addr=addr,box=box,short_ids=fmt([str(t[1]) for t in shorter])))
c.save(d/'replacements.tsv',cases1)
c.save(d/'wide.tsv',examples)

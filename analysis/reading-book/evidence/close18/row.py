from .extract import *
def main():
    ps=source()
    vis,old=exposures()
    data=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
            u=r.sites
            w=[full(a) if a.codes else '?' for a in u]
            def at(k):
                return w[k:k+3]==['G64','G57','G8'] and k+3<len(u) and w[k+3] in ('G54','G63') and u[k].seg==u[k+3].seg
            for i in range(len(u)-3):
                if not at(i):continue
                k=i+4
                l=i>0 and u[i-1].seg==u[i].seg
                h=k<len(u) and u[k].seg==u[k-1].seg
                data.append(dict(scan=s,folio=p['label'],row=r.n,first=u[i].ink,last=u[k-1].ink,box=box(u[i:k]),end=w[k-1],prev=w[i-1] if l else '',after=w[k] if h else '',
                    left=gap(u[i-1],u[i]) if l else '',right=gap(u[k-1],u[k]) if h else '',again=int(h and at(k)),gaps=text(str(gap(a,b)) for a,b in pairwise(u[i:k])),
                    leftcut=p['evidence'][u[i-1].idx][0] if l else '',rightcut=p['evidence'][u[k-1].idx][0],packet=int(any((str(s),str(v.ink)) in vis for v in u[i:k]))))
    write(O/'row.tsv',data)
    for k in ('G54','G63'):
        g=[t for t in data if t['end']==k]
        print(k,len(g))
        for side,tag in [('right','after'),('left','prev')]:
            for q in (None,'G5' if tag=='after' else 'G54'):
                z=[t[side] for t in g if t[side]!='' and (not q or t[tag]==q)]
                print(tag,q,len(z),sum(x>=15 for x in z),sum(x<=2 for x in z))
if __name__=='__main__':main()

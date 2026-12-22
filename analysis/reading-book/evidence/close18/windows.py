from .extract import *
def fold3(w):return 'G3' if w in {'G3a','G3b'} else w
def main():
    ps=source()
    choices={t['first']:t for t in table(O/'book.tsv') if t['first'] in ('113005008','185015032','162041033','191041018')}
    found=[]
    for site,t in choices.items():
        w=(t['A']+' '+t['B']).split()
        split=len(t['A'].split())
        for s,rr in rows(ps).items():
            if s in BAN or not 3<=s<=206:continue
            p=ps[s-1]
            for r in rr:
                if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
                u=r.sites
                ww=[full(a) if a.codes else None for a in u]
                for i in range(len(u)+1-len(w)):
                    k=i+len(w)
                    v=u[i:k]
                    if v[0].seg!=v[-1].seg or list(map(fold3,w))!=list(map(fold3,ww[i:k])):continue
                    gaps=[gap(x,y) for x,y in pairwise(v)]
                    found.append(dict(template=site,exact=int(ww[i:k]==w),scan=s,folio=p['label'],row=r.n,first=v[0].ink,last=v[-1].ink,box=box(v),sites=text(ww[i:k]),
                        cuts=text(str(j) for j,a in enumerate(v[:-1],1) if p['evidence'][a.idx][0]!='none'),
                        chosen=split,center=gaps[split-1],gaps=text(map(str,gaps)),
                        left=gap(u[i-1],u[i]) if i and u[i-1].seg==u[i].seg else '',right=gap(u[k-1],u[k]) if k<len(u) and u[k-1].seg==u[k].seg else '',
                        after=p['evidence'][v[-1].idx][0],role='inside' if k<len(u) else ('turn' if r.next else 'edge'),
                        ink=u[k].ink if k<len(u) else r.next.sites[0].ink if r.next else '',photo=str(ROOT/p['source']),yale=p['yale']))
    write(O/'windows.tsv',found)
if __name__=='__main__':main()

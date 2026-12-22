from .predict import *
def main():
    ps=edition()
    cases=[]
    vocab=set()
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206 or leaf(s)==leaf(145) or s in (145,146):continue
        for r in rr:
            if not eligible(r,ps[s-1]):continue
            for _,members in groupby(r.sites,key=lambda a:a.seg):
                u=list(members)
                vocab.update(neutral(tuple(full(a) for a in u if a.codes)))
                for j in range(len(u)-4):
                    v=u[j:j+5]
                    if any(not a.codes for a in v):continue
                    p,x,y,z,f=map(full,v)
                    if (x,y,z) not in [('G2','G296','G75'),('G2','G87','G54')]:continue
                    dl,i,k,dr=[gap(a,b) for a,b in pairwise(v)]
                    cases.append(dict(scan=s,row=r.n,ink=v[1].ink,first=v[0].ink,last=v[-1].ink,band=panel(s),core=z,pre=p,curl=int(p=='G63'),answer=neutral((f,))[0],left=dl,i=i,k=k,right=dr))
    for core in ('G75','G54'):
        for band in range(7):
            train=[r for r in cases if r['core']==core and r['band'] not in {0,band}]
            dist=Counter(r['answer'] for r in train)
            p={k:(dist[k]+1)/(len(train)+len(vocab)) for k in sorted(vocab)}
            for curl in (1,0):
                d=Counter(r['answer'] for r in train if r['curl']==curl)
                q={k:(d[k]+4*p[k])/(sum(d.values())+4) for k in p}
                for r in cases:
                    if (r['core'],r['band'],r['curl'])!=(core,band,curl):continue
                    y=r['answer']
                    r.update(vocab=len(vocab),n=len(train),same=sum(d.values()),firstGuess=max(p,key=p.get),secondGuess=max(q,key=q.get),bits=math.log2(q[y]/p[y]))
    write(OUT/'far.tsv',cases)
    scores=[]
    for core in ('G75','G54'):
        for curl in (1,0,None):
            for mode in ('all','reserve','development'):
                v=[r for r in cases if r['core']==core and curl in (r['curl'],None) and (mode=='all' or (r['band']==0)==(mode=='reserve'))]
                if not v:continue
                scores.append(dict(core=core,curl='either' if curl is None else curl,sample=mode,n=len(v),leaves=len({leaf(r['scan']) for r in v}),left=sum(r['left']>=15 for r in v),inside=sum(max(r['i'],r['k'])>=15 for r in v),right=sum(r['right']>=15 for r in v),base=sum(r['answer']==r['firstGuess'] for r in v),plus=sum(r['answer']==r['secondGuess'] for r in v),bits=mean(r['bits'] for r in v)))
    write(OUT/'far-scores.tsv',scores)
if __name__=='__main__':main()

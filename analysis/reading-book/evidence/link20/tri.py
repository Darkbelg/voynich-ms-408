from .base import *
def main():
    triples=[]
    for r,u,w in segments(edition()):
        for i in range(1,len(w)-1):
            a,c,b=w[i-1:i+2]
            if c not in ('G296','G87') or set((a,b))&{'?','!'}:continue
            l,m,n=u[i-1:i+2]
            triples.append(dict(scan=r.s,row=r.n,ink=m.ink,band=panel(r.s),first=l.ink,last=n.ink,left=a,middle=c,right=b,dl=gap(l,m),dr=gap(m,n),box=box([l,m,n])))
    write(OUT/'triples.tsv',triples)
    samples=[];summary=[]
    for middle,right in [('G296','G75'),('G87','G54')]:
        for cut in (10,15,20):
            for scan,z in groupby((a for a in triples if a['middle']==middle),key=lambda a:a['scan']):
                u=list(z)
                x=[a for a in u if a['left']=='G2']
                y=[a for a in u if a['right']==right]
                hits=[a for a in x if a['right']==right]
                def l(a):return a['dl']<cut
                def r(a):return a['dr']<cut
                def both(pool):return sum(l(t) and r(t) for t in pool)
                n=len(u);h=len(hits);i=len(x);j=len(y)
                a=sum(map(l,x));b=sum(map(r,y))
                ex=[t for t in x if t['right']!=right]
                ey=[t for t in y if t['left']!='G2']
                controls=bool(ex and ey)
                samples.append(dict(scan=scan,middle=middle,cut=cut,band=panel(scan),n=n,l=i,r=j,actual=h,null=i*j/n,var=i*j*(n-i)*(n-j)/n**2/max(n-1,1),leftclose=a,rightclose=b,tight=both(hits),nulltight=a*b/n,pairclose=a*b*h/(i*j) if h else 0,matched=h if controls else 0,matchedtight=both(hits) if controls else 0,expectedtight=sum(map(l,ex))*sum(map(r,ey))*h/(len(ex)*len(ey)) if controls else 0,closepool=both(u),closeboth=both(x)*both(y)/max(1,both(u))))
            for sample in ['all','reserve','development']:
                s=[t for t in samples if t['middle']==middle and t['cut']==cut and (sample=='all' or (sample=='reserve')==(t['band']==0))]
                summary.append(dict(middle=middle,cut=cut,sample=sample,scans=len(s),**{k:sum(t[k] for t in s) for k in list(s[0])[4:]}))
    write(OUT/'by-scan.tsv',samples)
    write(OUT/'totals.tsv',summary)
if __name__=='__main__':main()

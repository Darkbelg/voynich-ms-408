from .base import *
from bisect import bisect_left
def span(u):
    return max(a.box[2] for a in u)-min(a.box[0] for a in u)
def cases(data,k):
    for r,u,w,d,dec in data:
        intervals=list(groups(u,w,d,dec,k))
        for (i,j),(m,h) in pairwise(intervals):
            if j!=m:continue
            for b in (j-1,j):
                if min(b-i,h-b-1)<2 or max(b-i,h-b-1)>7:continue
                yield dict(scan=r.s,row=r.n,panel=panel(r.s),segment=u[0].ink,first=u[i].ink,last=u[h-1].ink,
                    x=u[b].ink,left=u[b-1].ink,right=u[b+1].ink,position=w[b],answer=int(j>b),
                    widthL=span(u[i:b]),widthR=span(u[b+1:h]),gapL=d[b],gapR=d[b+1],bookL=dec[b],bookR=dec[b+1],
                    L=w[i:b],R=w[b+1:h],prior=w[i-1],after=w[h],box=box(u[i-1:h+1]))
def natural(t):
    return t['L'],(t['position'],),t['R']
def attachment(t,c,edge):
    l,x,r=natural(t)
    a,b,p,q=c[l+x],c[r],c[l],c[x+r]
    def e(v):
        n=edge[v]
        return (n[1]+1)/(n.total()+2)
    k=e(l[-1:]+x)
    j=e(x+r[:1])
    return dict(pre=a,post=b,short=p,long=q,both=int(min(a,b,p,q)>0),
        independent=sign((a+.5)*(b+.5)-(p+.5)*(q+.5)),pair=sign(j-k),
        known=int((a*b>0)+(p*q>0)))

def counts(data,k,f):
    c=Counter()
    edge=defaultdict(Counter)
    pairs=Counter()
    widths=defaultdict(list)
    for r,u,w,d,dec in data:
        if not fit(r.s,f):continue
        for i in range(1,len(w)):
            if w[i-1] and w[i] and -25<=d[i]<=150:
                cut=dec[i]=='space' if k=='book' else d[i]>=k
                edge[w[i-1:i+1]][int(cut)]+=1
        windows=list(groups(u,w,d,dec,k))
        for i,j in windows:
            if j-i>8:continue
            y=w[i:j]
            c[y]+=1
            if len(y)>=2:widths['',len(y)].append((span(u[i:j]),y))
            if len(y)>2:
                widths['R',len(y)-1,y[0]].append((span(u[i+1:j]),y[1:]))
                widths['L',len(y)-1,y[-1]].append((span(u[i:j-1]),y[:-1]))
        for (i,j),(m,h) in pairwise(windows):
            if j==m:pairs[w[i:j],w[j:h]]+=1
    for v in widths.values():v.sort()
    return c,edge,pairs,widths
def nearby(widths,key,W):
    pool=widths.get(key,[])
    return {r for _,r in pool[bisect_left(pool,(W-15,)):bisect_left(pool,(W+16,))]}
def nearby_counts(data,f,needed):
    c=Counter()
    for r,u,w,d,dec in data:
        if not fit(r.s,f):continue
        for i in range(1,len(w)-2):
            if not all(w[i-1:i+2]) or not all(-25<=v<=150 for v in d[i:i+2]):continue
            for j in range(i+2,min(len(w),i+8)):
                if not w[j] or not -25<=d[j]<=150:break
                if w[i:j] in needed:
                    c[w[i-1],w[i:j],w[j]]+=1
    return c

def recover(t,side,c,pairs,widths,local,total):
    l,x,y=natural(t)
    left=side=='L'
    if left:l,y=y,l
    W=t['width'+side]
    n=len(y)
    apart=nearby(widths,('',n),W)
    together=nearby(widths,(side,n,x[0]),W)
    pool=apart|together
    methods=['apart','together','freq','neighbours','joint','links','oracle']
    def scores(r):
        a,b=(x+l,r) if left else (l+x,r)
        d,e=(l,r+x) if left else (l,x+r)
        ca,cb,cd,ce=c[a],c[b] if r in apart else 0,c[d],c[e] if r in together else 0
        count=local[t['prior'],r,x[0]] if left else local[x[0],r,t['after']]
        A=(ca+.5)*cb
        B=(cd+.5)*ce
        AB=(pairs[b,a] if left else pairs[a,b]) if cb else 0
        DE=(pairs[e,d] if left else pairs[d,e]) if ce else 0
        return (cb,ce,cb+ce,count,max(A,B),max(10*A+AB*total,10*B+DE*total),cb if t['answer']!=int(left) else ce)
    vals={r:scores(r) for r in pool}
    def result(pos,g):
        best=max((vals[r][pos] for r in g),default=0)
        if not best:return 0,''
        hits=sorted(r for r in g if vals[r][pos]==best)
        return int(y in hits)/len(hits),'|'.join(' '.join(r) for r in hits)
    rec=dict(target=side,hidden=' '.join(y),n=n,candidates=len(pool),
        apart_n=len(apart),together_n=len(together),shared=len(apart&together),available=int(y in pool),
        fixed=int(t['answer']!=int(left)))
    for keep in (False,True):
        g=pool if not keep else {r for r in pool if r[0]==y[0] and r[-1]==y[-1]}
        if keep:rec.update(ends_n=len(g),ends_both=int(len(g&apart)>=2 and len(g&together)>=2))
        for i,method in enumerate(methods):
            key=('ends_' if keep else '')+method
            rec[key],guess=result(i,g)
            if not keep and method in ('freq','joint','links','neighbours'):rec[key+'_guess']=guess
    return rec

def main():
    data=list(dataset(edition()))
    guesses=[]
    snaps=[]
    for k in (15,10,20,'book'):
        allcases=list(cases(data,k))
        print(k,len(allcases),flush=True)
        for f in [0,*range(1,7)]:
            z=[t for t in allcases if t['panel']==f or (f==0 and t['panel']==7)]
            c,edge,pairs,widths=counts(data,k,f)
            total=c.total()
            if k==15:
                needed={r for vv in widths.values() for _,r in vv}
                local=nearby_counts(data,f,needed)
            for t in z:
                rec=dict(cut=k,**t,**attachment(t,c,edge))
                for key in ('L','R'):rec[key]=' '.join(t[key])
                snaps.append(rec)
                if k==15:
                    for side in ('R','L'):
                        guesses.append(dict(**rec,**recover(t,side,c,pairs,widths,local,total)))
    write(OUT/'cuts.tsv',snaps)
    write(OUT/'answers.tsv',guesses)
if __name__=='__main__':main()

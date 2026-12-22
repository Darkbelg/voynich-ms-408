"""Predict spaces at all interior sites without seeing their distances."""
from .base import *

def train(data,k=15):
    counts=defaultdict(Counter)
    words=Counter()
    for r,u,w,d,dec in data:
        if not fit(r.s,7):continue
        for a,b in groups(u,w,d,dec,k):
            if b-a<=8:words[w[a:b]]+=1
        for i in range(1,len(u)):
            if not -25<=d[i]<=150:continue
            for j in (1,2):
                z=w[i-j:i+j]
                if len(z)==2*j and all(z):counts[z][int(d[i]>=k)]+=1
    return counts,words

def cuts(w,c):
    n=len(w)
    total=c.total()
    def mass(i,j):
        return (c[w[i:j]] or (0.25 if j-i==1 else 0))/total
    f=[1.]
    for j in range(1,n+1):
        f.append(sum(f[i]*mass(i,j) for i in range(max(0,j-8),j)))
    b=[0.]*n+[1.]
    for i in range(n-1,-1,-1):
        b[i]=sum(b[j]*mass(i,j) for j in range(i+1,min(n,i+8)+1))
    return [f[i]*b[i]/f[n] for i in range(n)]
def predict(data):
    counts,words=train(data)
    for r,u,w,d,dec in data:
        if panel(r.s)!=7:continue
        scores={}
        for known,jj in groupby(range(len(u)),key=lambda i:bool(w[i])):
            if not known:continue
            ii=list(jj)
            scores.update(zip(ii,cuts(w[ii[0]:ii[-1]+1],words)))
        for i in range(1,len(u)):
            entry=dict(scan=r.s,row=r.n,segment=u[0].ink,ink=u[i-1].ink,following=u[i].ink,trial=dec[i],px=d[i],pair='',four='',whole='')
            if all(w[i-1:i+1]):
                a=counts[w[i-1:i+1]]
                p=(a[1]+1)/(a.total()+2)
                entry.update(pair=round(p,6),whole=round(scores[i],6))
                if i>=2 and i+2<=len(u) and all(w[i-2:i+2]):
                    b=counts[w[i-2:i+2]]
                    entry['four']=round((b[1]+10*p)/(b.total()+10),6)
            yield entry
if __name__=='__main__':
    data=list(dataset(edition()))
    actual={u[0].ink for r,u,*_ in data if panel(r.s)==7}
    print(len(actual),FREE-actual)
    out=list(predict(data))
    write(OUT/'predicted.tsv',out)
    print(len(out))

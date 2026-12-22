from .base import *
import math,csv,gzip,sys
from functools import lru_cache
def source(ps,reverse):
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if not eligible(r,p):continue
            for _,members in groupby(r.sites,key=lambda a:a.seg):
                u=list(members)
                if reverse:u.reverse()
                for j in range(len(u)-5):
                    a=u[j:j+6]
                    if any(not v.codes for v in a[:4]+a[-1:]):continue
                    y=full(a[4])
                    if not a[4].codes and y!='?':continue
                    links=[(b,c) if not reverse else (c,b) for b,c in pairwise(a)]
                    d=[gap(b,c) for b,c in links]
                    if min(d)<-25 or max(d)>150:continue
                    def kind(kk):return ('split' if any(kk[:-1]) else 'whole') if kk[-1] else 'other'
                    dots=kind([p['evidence'][b.idx][0]=='space' for b,c in links])
                    px=kind([g>=15 for g in d])
                    ctx=tuple(full(v) for v in a[:4]+a[-1:])
                    yield (s,r.n,a[4].ink,a[0].ink,a[5].ink,panel(s),dots,px,ctx,y)
def train(examples,suppress=False):
    overall=Counter()
    counts=defaultdict(Counter)
    for rec in examples:
        ctx,y=rec[-2:]
        if y=='?':continue
        if suppress:ctx=neutral(ctx)
        overall[y]+=1
        for i in range(4):counts[ctx[i:]][y]+=1
    @lru_cache(maxsize=60000)
    def predict(ctx):
        ar=[]
        scores=None
        for i in (3,2,1,0):
            freq=counts.get(ctx[i:],{})
            n=sum(freq.values())
            if i==3:
                scores=dict(freq or overall)
                tot=n or overall.total()
            elif n:
                scores={k:v*4 for k,v in scores.items()}
                for k,v in freq.items():scores[k]=scores.get(k,0)+v*tot
                tot*=n+4
            winner=min(scores,key=lambda k:(-scores[k],-overall[k],k))
            ar.append((winner,n,freq.get(winner,0),scores[winner]/tot,scores,tot))
        return ar
    return predict
def neutral(ctx):
    return tuple('+'.join('G3' if b in ('G3a','G3b','G3u') else b for b in a.split('+')) for a in ctx)
def folder(direction,mask):
    return OUT/(('neutral-' if mask else '')+direction+'.tsv.gz')
def read(direction,mask=False):
    with gzip.open(folder(direction,mask),'rt') as f:
        yield from csv.DictReader(f,delimiter='\t')
def run(ps,direction,mask):
    cases=list(source(ps,direction=='reverse'))
    with gzip.open(folder(direction,mask),'wt',compresslevel=3) as f:
        writer=None
        for b in range(7):
            pr=train((t for t in cases if t[5] not in {0,b}),mask)
            for s,row,ink,first,last,band,book,px,ctx,y in cases:
                if band!=b:continue
                q=neutral(ctx) if mask else ctx
                rec=dict(scan=s,row=row,ink=ink,first=first,last=last,band=b,book=book,px=px,context=text(ctx),answer=y)
                for i,(w,n,c,p,freq,tot) in enumerate(pr(q),1):
                    for key,v in zip(('guess','n','votes','conf','log'),(w,n,c,round(p,7),round(math.log2(max(1e-6,freq.get(y,0)/tot)),8) if y!='?' else '')):
                        rec[key+str(i)]=v
                if writer==None:
                    writer=csv.DictWriter(f,fieldnames=rec,delimiter='\t',lineterminator='\n')
                    writer.writeheader()
                writer.writerow(rec)
            pr.cache_clear()
    print(direction,mask,len(cases),flush=True)
if __name__=='__main__':
    ps=edition()
    for mask in [False,True]:
        for d in ['forward','reverse']:run(ps,d,mask)


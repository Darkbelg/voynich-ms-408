"""Score exact withheld continuations without seeing gaps, divisions or any later sign."""
from .collect import OUT, A, B, table, write
from collections import defaultdict, Counter
from math import log2
from random import Random

def train(u, band):
    counts=defaultdict(Counter)
    for t,x,y in u:
        if t['band'] in ('0',band):continue
        for n in range(len(x)+1):
            counts[x[len(x)-n:]][y]+=1
    return counts

def score(counts, x, y):
    p=1/4096  # broad prior, unseen forms have equal mass, five prior observations per step
    z=[]
    for n in range(len(x)+1):
        c=counts[x[len(x)-n:]]
        p=(c[y]+5*p)/(c.total()+5)
        z.append(log2(p))
    return z

def trials(data, pos, exact, width):
    u=[]
    for t in data:
        if [t['f'+str(j)] for j in range(pos)]!=(A+B)[:pos]:continue
        x=tuple(t['f'+str(i)] for i in range(-width,0))
        y=t['f'+str(pos)]
        if any(z in ('','?') for z in (*x,y)):continue
        # Mode 2 masks the supplementary selection only, including G3u.
        if exact==2:
            x=tuple('G3' if t['tipSource'+str(j)]=='supplement' else a
                    for j,a in enumerate(x,-width))
        if not exact:x=tuple('G3' if a in ('G3a','G3b','G3u') else a for a in x)
        u.append((t,x,y))
    fits={b:train(u,b) for b in sorted({t['band'] for t,x,y in u})}
    records=[]
    lookup={}
    for t,x,y in u:
        b=t['band']
        c=fits[b]
        if (b,x) not in lookup:
            lookup[b,x]={label:score(c,x,label) for label in sorted(c[()])}
        v=lookup[b,x]
        r=dict(pos=pos,exact=exact,width=width,bar=t['bar'],scan=t['scan'],band=b,long=t['long'],answer=y)
        for k,s in enumerate(score(c,x,y)):
            r['log'+str(k)]=round(s,6)
            r['guess'+str(k)]=max(v,key=lambda label:v[label][k])
        records.append(r)
    return u,records,fits

def summary(data,pos,exact,width):
    rng=Random(62627)
    u,records,fits=trials(data,pos,exact,width)
    for cohort in ('all','reserve','trainbands','long'):
        ind=[i for i,(t,x,y) in enumerate(u) if cohort=='all' or
             cohort=='reserve' and t['band']=='0' or cohort=='trainbands' and t['band']!='0'
             or cohort=='long' and t['long']=='1']
        if not ind:continue
        for start,end in [(0,width)]+[(k,k+1) for k in range(width)]:
            # Fixed out-of-band predictions. Reassign withheld answers among
            # windows from the same scan, keeping shorter predictor identical.
            strata=defaultdict(list)
            for i in ind:
                t,x,y=u[i]
                strata[t['scan'],x[len(x)-start:]].append(i)
            def value(i,j):
                t,x,_=u[i]
                v=score(fits[t['band']],x,u[j][2])
                return v[end]-v[start]
            sums=[0.0]*999
            movable=0
            gain=sum(value(i,i) for i in ind)
            for ids in strata.values():
                if len({u[i][1][-end:] for i in ids})<2 or len({u[i][2] for i in ids})<2:
                    v=sum(value(i,i) for i in ids)
                    sums=[z+v for z in sums]
                    continue
                movable+=len(ids)
                mat=[[value(i,j) for j in ids] for i in ids]
                order=list(range(len(ids)))
                for j in range(len(sums)):
                    rng.shuffle(order)
                    sums[j]+=sum(row[k] for row,k in zip(mat,order))
            def hits(k):
                return sum(records[i]['guess'+str(k)]==records[i]['answer'] for i in ind)
            yield dict(pos=pos,exact=exact,width=width,cohort=cohort,base=start,test=end,n=len(ind),
                       hitsBase=hits(start),hitsTest=hits(end),gainBits=round(gain,4),
                       bitsEach=round(gain/len(ind),5),movable=movable,
                       shuffleMeanBits=round(sum(sums)/len(sums),4),
                       shufflesAtLeast=sum(z>=gain-1e-8 for z in sums))

if __name__=='__main__':
    data=list(table(OUT/'cases.tsv'))
    totals=[]; predictions=[]
    for width,pos in [(2,2),(2,3),(2,4),(3,2)]:
        for exact in (0,1,2):
            totals.extend(summary(data,pos,exact,width))
            predictions.extend(trials(data,pos,exact,width)[1])
    write(OUT/'scores.tsv',totals)
    for width in (2,3):
        write(OUT/f'predictions{width}.tsv',[t for t in predictions if t['width']==width])

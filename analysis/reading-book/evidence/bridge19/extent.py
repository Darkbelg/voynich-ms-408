"""Spacing and scan-matched comparisons apart from the sign predictions."""
from .collect import OUT, table, write
from collections import Counter,defaultdict
from statistics import median
from math import comb

def tall(t):
    return t['f-1'] in ('G3','G3a','G3b','G3u')

def valid(t):
    return all(t[k] not in ('','?') for k in ('f-2','f-1','f2'))

def sets(data):
    yield 'all',data
    yield 'short',[t for t in data if t['f2']=='G54']
    yield 'long',[t for t in data if t['long']=='1']
    yield 'long hook',[t for t in data if t['long']=='1' and t['f2']=='G63']
    for label,rule in [
            ('long loop',lambda t:t['long']=='1'),
            ('other tall loop',lambda t:tall(t) and t['long']=='0' and t['f-2'] not in ('','?')),
            ('other loop',lambda t:not tall(t) and t['f-1'] not in ('','?')),
            ('head long loop',lambda t:t['long']=='1' and t['f-3']=='G1'),
            ('other long loop',lambda t:t['long']=='1' and t['f-3'] not in ('G1','','?'))]:
        yield label,[t for t in data if t['f2']=='G54' and rule(t)]
    for name in ('forward','reverse'):
        yield name,[t for t in data if t[name]=='1']
    yield 'long forward',[t for t in data if t['forward']==t['long']=='1']

def interval(rows, j):
    return [int(t['d'+str(j)]) for t in rows if t['d'+str(j)]!='']

def gaps(data):
    for name,rows in sets(data):
        for j in range(-3,6):
            w=interval(rows,j)
            yield dict(sample=name,n=len(rows),before=j,known=len(w),median=median(w) if w else '',
                       **{f'wide{q}':sum(d>=q for d in w) for q in (10,15,20)})

def edges(data):
    for name,rows in sets(data):
        for k in (10,15,20):
            for start in (-3,-2,-1,0):
                for stop in (3,5):
                    W=[intervals for t in rows if len(intervals:=[int(t['d'+str(j)]) for j in range(start,stop+1) if t['d'+str(j)]!=''])==stop-start+1]
                    yield dict(sample=name,k=k,start=start,stop=stop,n=len(rows),known=len(W),
                        isolated=sum(d[0]>=k and d[-1]>=k>max(d[1:-1]) for d in W))

def comparisons(data):
    for name,select,side in [
        ('ring before tall',tall,lambda t:t['long']=='1'),
        ('tall after ring',lambda t:t['f-2']=='G87',tall),
        ('ring tall',lambda t:True,lambda t:t['long']=='1'),
        ('head before long',lambda t:t['long']=='1' and t['f-3'] not in ('','?'),lambda t:t['f-3']=='G1'),
        ('return vs free',lambda t:t['long']=='1' and t['f-1'] in ('G3a','G3b'),lambda t:t['f-1']=='G3b')]:
        u=[t for t in data if valid(t) and select(t)]
        sides=defaultdict(lambda:[Counter(),Counter()])
        for t in u:sides[t['scan']][int(side(t))][t['f2']]+=1
        for outcome in ('G54','G63','G64'):
            matched=[(a,b) for a,b in sides.values() if a and b]
            deltas=[b[outcome]/b.total()-a[outcome]/a.total() for a,b in matched]
            win=sum(d>0 for d in deltas)
            loss=sum(d<0 for d in deltas)
            p=min(1.,2*sum(comb(win+loss,i) for i in range(min(win,loss)+1))/2**(win+loss))
            rec=dict(contrast=name,outcome=outcome)
            for i,tag in enumerate(('control','target')):
                a=sum((z[i] for z in sides.values()),Counter())
                rec.update({tag:a[outcome],tag+'N':a.total()})
            yield dict(rec,paired=len(matched),higher=win,lower=loss,signP=round(p,5),
                  meanDifference=round(sum(deltas)/len(deltas),5) if deltas else '')

if __name__=='__main__':
    data=list(table(OUT/'cases.tsv'))
    for fn in (gaps,edges,comparisons):write(OUT/(fn.__name__+'.tsv'),list(fn(data)))

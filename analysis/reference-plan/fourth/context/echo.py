"""Post hoc check after seeing the local repetition at 190002026."""
from pathlib import Path
import sys
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'full'))
from find import c, triples, key, block, rep
tr={}
counts=defaultdict(Counter)
within=defaultdict(Counter)
for t in triples():
    x,w,y=key(t,True)
    m=t[1][0]
    tr[m.ink]=x,w,y,block[m.scan]
    if w[-1]!='G75':
        for k in range(2,len(w)-1):
            counts[w[:k]][w[k:]]+=1
            within[w[:k],block[m.scan]][w[k:]]+=1
def best(cnt):
    top=cnt.most_common(2)
    if top and (len(top)==1 or top[0][1]>top[1][1]):return rep(top[0][0])
    return ''
details=[]
for row in c.rows(d/'index-strict.tsv'):
    if row['independent']!='1':continue
    x,w,y,b=tr[int(row['ink'])]
    a=tuple(row['prefix'].split())
    pool=counts[a]-within[a,b]
    assert row['common']==best(pool)
    def seen(e):return int(x[-len(e):]==e)+int(y[-len(e):]==e)
    ends=Counter({e:n for e,n in pool.items() if seen(e)})
    local=best(ends)
    guess=tuple(row['left'].split())
    details.append(dict(ink=row['ink'],prefix=row['prefix'],before=rep(x),after=rep(y),truth=row['truth'],kind=row['kind'],prediction=row['left'],opening=row['common'],copies=seen(guess),echo=local,echo_else_opening=local or row['common']))
c.save(d/'echo.tsv',details)
out=[]
for k in ('two','more','both','short'):
    for test,pick in [('all',lambda r:True),('copy',lambda r:r['copies']>0),('not_copy',lambda r:r['copies']==0),('other_openings',lambda r:r['prefix']!='G1 G87')]:
        dd=[r for r in details if pick(r) and (r['kind']==k or k=='both' and r['kind']!='short')]
        out.append(dict(kind=k,test=test,count=len(dd),**{method:sum(r['truth']==r[method] for r in dd) if k!='short' else '' for method in ('prediction','opening','echo_else_opening')}))
c.save(d/'echo-scores.tsv',out)

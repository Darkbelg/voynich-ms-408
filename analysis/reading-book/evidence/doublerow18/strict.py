"""Common-support and horizontal controls, chosen after the primary comparison."""
from .select import O,table,write,edition,rows,box
from .score import credit
from itertools import pairwise
from statistics import mean
from collections import defaultdict
def start():
    scores={(t['mode'],t['shift'],t['start']):t for t in table(O/'scores.tsv')}
    before={(str(s),str(r.n)):list(map(int,box(q.sites).split())) for s,rr in rows(edition()).items() for q,r in pairwise(rr) if q.next is r}
    def width(b):return b[2]-b[0]
    def width_prev(t):return width(before[t['scan'],t['row']])
    def score(p,m,j,name='total'):
        if any((m,str(j),p[k]) not in scores for k in ('start','control')):return None
        a,b=[float(scores[m,str(j),p[k]][name]) for k in ('start','control')]
        return credit(a-b)
    data=[]
    for p in table(O/'pairs.tsv'):
        if p['shift']!='0':continue
        a,b=[scores[p['mode'],'0',p[k]] for k in ('start','control')]
        x,y=[list(map(int,t['box'].split())) for t in (a,b)]
        w=abs(width(x)-width(y))
        d=abs(x[0]-y[0])
        last=abs(width_prev(a)-width_prev(b))
        same=a['left']==b['left'] and a['right']==b['right']
        a2=score(p,p['mode'],1)
        a3=score(p,p['mode'],2)
        q=score(p,'px',0) if int(p['agree']) else None
        if q is not None:
            for t in (a,b):
                u=scores['px','0',t['start']]
                assert all(t[k]==u[k] for k in ('first','middle','last','left','right'))
        data.append(dict(p,dx=d,dwidth=w,dprevious=last,geo=int(w<=100 and d<=100 and last<=150),exact=int(same),later1=a2,later2=a3,cuts=q))
    write(O/'geometry.tsv',data)
    write(O/'same.tsv',[t for t in data if t['exact']])
    out=[]
    by=defaultdict(list)
    for t in data:
        for scope in ('all',t['panel']):
            for sample,ok in (('geometry',t['geo']),('geometry_close',t['geo'] and int(t['close'])),
                ('shift', t['later1']!=None and t['later2']!=None),('agree',t['cuts']!=None),
                ('agree_close', t['cuts']!=None and int(t['close'])),('three', t['cuts']!=None and int(t['close']) and t['geo'])):
                if ok:by[t['mode'],t['region'],t['contrast'],scope,sample].append(t)
    for (mode,reg,con,sc,sam),q in sorted(by.items()):
        z=dict(mode=mode,region=reg,contrast=con,scope=sc,sample=sam,n=len(set(t['start'] for t in q)),pairs=len(q),pages=len(set(t['scan'] for t in q)))
        for k in ('total','reverse','pooled','later1','later2','cuts'):
            z[k]=''
            if all(t[k]!=None for t in q):
                cells=defaultdict(list)
                for t in q:cells[t['start']].append(float(t[k]))
                z[k]=round(mean(mean(a) for a in cells.values()),4)
        out.append(z)
    write(O/'strict.tsv',out)
if __name__=='__main__':start()

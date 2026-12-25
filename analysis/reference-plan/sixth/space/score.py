"""Estimate room before the cups and compare with width after writing."""
from pathlib import Path
from statistics import median, mean
from math import exp, log2
from itertools import groupby
from collections import defaultdict, Counter
import csv, sys
D = Path(__file__).resolve().parent
A = D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c

def save(name, table):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(table[0]),delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(table)
def rnd(x): return round(x,5) if isinstance(x,float) else x
def ratio(a):
    return rnd(mean(a)) if a else ''
def width(m): return m.box[2]-m.box[0]
def height(m): return m.box[3]-m.box[1]
def centre(m): return (m.box[0]+m.box[2])/2
def right(l): return max(m.box[2] for m in l)
def fragments(line):
    return [list(z) for _,z in groupby(line,key=lambda m:m.seg)]
def distance(l,x):
    return max(0,min(m.box[0] for m in l)-x,x-right(l))

stars={(int(r['scan']),int(r['row'])) for r in c.rows(A/'reading-book/evidence/succession/alignment.tsv')}
ss={s for s,n in stars}
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
L={(s,l[0].line):l for s,ll in book.items() for l in ll if l and l[0].kind=='line'}
parts={128,129,130,132,156,164,165,171,179,181}
def room(s,n,x):
    rows=[j for (k,j) in L if k==s and j!=n and
        (s not in ss or ((s,j+1) in L and (s,j+1) not in stars))]
    js=sorted(rows,key=lambda j:(abs(j-n),j))[:8]
    if len(js)<8:return {}
    ff=[min(fragments(L[s,j]),key=lambda l:distance(l,x)) for j in js]
    edges=sorted(map(right,ff))
    steps=[b.box[0]-a.box[0] for l in ff for a,b in zip(l,l[1:]) if not a.after and b.box[0]>a.box[0]]
    if not steps:return {}
    scale=median(steps)
    return dict(other_rows=' '.join(map(str,js)),edges=' '.join(map(str,edges)),step=scale,
        room=rnd((edges[5]-x)/scale),mid=rnd((median(edges)-x)/scale))
allrows=[]
selection=Counter()
for (s,n),l in L.items():
    i=0
    for u in c.units([l]):
        start=i
        i+=len(u)
        p=int(u[0].base=='G1')
        r=u[p:]
        k=len(r)-4
        if k not in (1,2) or not all(m.certain for m in u):continue
        if c.seq(r,False)!=('G87','G3')+('G296',)*k+('G64','G75'):continue
        if not (u[0].before and u[-1].after):continue
        selection[p,'total']+=1
        if s in parts or u[0].seg!=u[-1].seg:
            selection[p,'excluded']+=1
            continue
        a,b=r[:2]
        prev=l[start-1] if start else None
        g=(u[0].box[0]-prev.box[2]) if prev and prev.seg==a.seg else None
        nxt=l[i] if i<len(l) else None
        gap=(nxt.box[0]-u[-1].box[2]) if nxt else None
        status='end' if not nxt else 'fragment' if nxt.seg!=a.seg else 'wide' if gap>=150 else 'ordinary'
        split='example' if s in (138,193) else ('test' if ((s-3)//4)%2 else 'dev')
        area='pool' if 135<=s<=154 else 'star' if s in (115,116) or 183<=s<=205 else 'other'
        w=words[u[0].word]
        base=dict(scan=s,folio=w['folio'],line=n,part=split,section=area,prefix=p,cups=k,ink=c.addr(u),box=c.boxes(u),
            assignments=' '.join(c.seq(u)),aliases=' '.join(str(m.aliases) for m in u if m.aliases),
            before=w['before'],after=w['after'],position=status,following_px='' if gap is None else gap,
            ring_x=a.box[0],ring_w=width(a),ring_h=height(a),shaft_w=width(b),shaft_h=height(b),tip=b.strict,
            dx=b.box[0]-a.box[0],dy=b.box[3]-a.box[3],prior_px='' if g is None else g,
            shaft=centre(b),curl=centre(r[-1]),occupied=centre(r[-2])-b.box[0]-.75*width(b),
            other_rows='',edges='',step='',room='',mid='')
        base.update(room(s,n,a.box[0]))
        allrows.append(base)
assert selection[0,'total']==438
print(selection)
R=[r for r in allrows if r['part']=='dev']
offset={k:median(r['curl']-r['shaft'] for r in R if r['cups']==k) for k in (1,2)}
print('Offset',offset)
def scanrow(r,d):
    l=L.get((r['scan'],r['line']+d),[])
    heights=[]
    for k in (1,2):
        x=r['shaft']+offset[k]
        heights.append([m.box[1 if d>0 else 3] for m in l if m.box[0]<=x+10 and m.box[2]>=x-10])
    if not all(heights):return ''
    a,b=heights
    return min(b)-min(a) if d>0 else max(a)-max(b)
for r in allrows:
    r.update(below=scanrow(r,1),above=scanrow(r,-1))

def inputs(r,name):
    x=[1,r['prefix'],r['section']=='pool',r['section']=='star']
    if name in ('room_only','both'):
        v=r['room']
        x.extend([v=='', 0 if v=='' else min(60,max(0,v))/20, v!='' and v<=8])
    if name in ('shape','both'):
        g=r['prior_px']
        x.extend([(r['ring_w']-30)/10,(r['ring_h']-30)/10,(r['shaft_w']-45)/10,(r['shaft_h']-70)/20,
            (r['dx']-30)/10,r['dy']/10,r['tip']=='G3a',r['tip']=='G3b',
            g=='',0 if g=='' else (max(-10,min(65,g))-25)/15])
    return x
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def predict(x,w):return 1/(1+exp(-dot(x,w)))
def fit(name):
    data=[(inputs(r,name),r['cups']-1) for r in R]
    w=[0.]*len(data[0][0])
    # Coordinate descent using each coordinate's global curvature bound.
    for _ in range(150):
        change=0.
        for j in range(len(w)):
            lam=4 if j else 0
            dw=(sum((y-predict(x,w))*x[j] for x,y in data)-lam*w[j])/(lam+sum(x[j]**2 for x,y in data)/4)
            w[j]+=dw
            change=max(change,abs(dw))
        if change<1e-8: break
    return w
models=['baseline','room_only','shape','both']
for tag in models:
    w=fit(tag)
    for r in allrows:
        r[tag]=round(predict(inputs(r,tag),w),9)
save('sites',allrows)
def wins(d):return int(d>0)+.5*int(d==0)
def pairs(rows,key):
    by=defaultdict(list)
    for r in rows:
        if r[key]!='':by[r['scan'],r['prefix']].append(r)
    result=[]
    for (s,p),ll in by.items():
        a=[r[key] for r in ll if r['cups']==2]
        b=[r[key] for r in ll if r['cups']==1]
        if a and b:result.append((s,[wins(i-j) for i in a for j in b]))
    return result
def description(rows,key):
    tt=[r for r in rows if r[key]!='']
    pp=pairs(rows,key)
    by=defaultdict(list)
    for s,xx in pp:by[s].extend(xx)
    flat=[v for s,l in pp for v in l]
    return dict(feature=key,sites=len(tt),twos=sum(r['cups']==2 for r in tt),matched_scans=len(by),pairs=len(flat),
        wins=sum(flat),fraction=ratio(flat),equal_scan=ratio([mean(v) for v in by.values()]),
        correct=sum((r[key]>=.5)==(r['cups']==2) for r in tt) if key in models else '',
        bits=ratio([-log2(r[key] if r['cups']==2 else 1-r[key]) for r in tt]) if key in models else '')
scores=[]
spaces=[]
clear=[]
for fold in ['dev','test']:
    for prefix in [0,1,'both']:
        rr=[r for r in allrows if r['part']==fold and prefix in ('both',r['prefix'])]
        for label,f in [('all',lambda r:True),('near',lambda r:r['room']!='' and r['room']<=8),
                ('firm',lambda r:r['before'] in ('clear','start') and r['after'] in ('clear','end')),
                ('star',lambda r:r['scan'] in ss),('pool',lambda r:r['section']=='pool')]:
            rows=[r for r in rr if f(r)]
            for key in ['room','mid','occupied']+models:
                scores.append(dict(fold=fold,prefix=prefix,sample=label,**description(rows,key)))
        for key in ['below','above']:
            use=[r for r in rr if r[key]!='']
            for k in [1,2]:
                choice=[r for r in use if r['cups']==k and r[key]]
                clear.append(dict(fold=fold,prefix=prefix,side=key,count=k,measured=sum(r['cups']==k for r in use),
                    differing=len(choice),correct=sum((r[key]>0)==(k==2) for r in choice),
                    fraction=ratio([int((r[key]>0)==(k==2)) for r in choice])))
        for name,f in [('all',lambda r:True),('near',lambda r:r['room']!='' and r['room']<=8),
                       ('far',lambda r:r['room']!='' and r['room']>8),('missing',lambda r:r['room']=='')]:
            for k in [1,2]:
                use=[r for r in rr if r['cups']==k and f(r)]
                spaces.append(dict(fold=fold,prefix=prefix,area=name,count=k,total=len(use),
                    **{a:sum(r['position']==a for r in use) for a in ('end','fragment','wide','ordinary')}))
save('summary',scores)
save('clearance',clear)
save('room',spaces)
save('sources',[r for r in c.rows(A/'dictionary/10-review/corpus/sources.csv') if int(r['order']) in {r['scan'] for r in allrows}])

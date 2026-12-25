"""Measure the outer tick against the four stars and the nearest-star predictions."""
from pathlib import Path
from math import hypot,atan2,degrees
import sys, csv, itertools
from collections import Counter
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'translation'))
import corpus as c
def table(file,data,head):
    with open(d/file,'w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(head.split());out.writerows(data)
C=4546,1696
D=3840,1109
def ang(x,y,o=C):return degrees(atan2(x-o[0],o[1]-y))%360
def diff(a,b):return abs((a-b+180)%360-180)
names=['NE','SE','SW','NW']
stars={x['sector']:(int(x['x']),int(x['y'])) for x in c.rows(a/'sky/reverse.csv') if x['sector'] in names}
def expected(angle):return min(range(4),key=lambda j: diff(ang(*stars[names[j]]),angle))
B=c.pages()
W={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
runs=list(c.units(B[124]))
rim=[r for r in runs if 27<=r[0].seg<=30]
labels=[r for r in runs if r[0].seg in (32,33,36,37,40,41,44,45)]
assert len(rim)==37 and len(labels)==8
def point(m):
    x,y,u,v=m.box
    return (x+u)/2,(y+v)/2
def angles(q):
    return [ang(*point(m)) for m in q]
def mid(a,b):return (a+((b-a+180)%360-180)/2)%360
A=[]
for name,pt in [('tick',D),*stars.items()]:
    az=ang(*pt)
    # Sensitivity to moving the assumed centre in either direction by 20 source pixels.
    vals=[ang(*pt,(C[0]+x,C[1]+y))-ang(*D,(C[0]+x,C[1]+y)) for x in range(-20,21,5) for y in range(-20,21,5)]
    A.append([name,*pt,round(az,2),round(diff(az,ang(*D)),2),round(min(vals),2),round(max(vals),2)])
table('bearing.tsv',A,'site x y degrees_from_top distance_from_tick min_signed_at_other_centres max_signed_at_other_centres')
gaps=[]
for l,r in zip(rim,rim[1:]+rim[:1]):
    p,q=l[-1],r[0]
    aa,bb=ang(*point(p)),ang(*point(q))
    gaps.append([p.ink,q.ink,round(aa,2),round(bb,2),round((bb-aa)%360,2),round(mid(aa,bb),2),W[p.word]['after']])
table('intervals.tsv',sorted(gaps,key=lambda r:-r[4]),'end next end_centre next_centre separation midpoint recorded_gap')
scores=[];obs=[]
def test(tag,data):
    # Rotate labels, keeping missing sites and adjacency within the circle.
    for i,(ident,az,n) in enumerate(data):
        j=expected(az)
        obs.append([tag,ident,round(az,2),names[j],j,n if n!=None else ''])
    for k in range(len(data)):
        score=[abs(expected(a)-data[(i+k)%len(data)][2]) for i,(ident,a,_) in enumerate(data) if data[(i+k)%len(data)][2]!=None]
        scores.append([tag,k,len(score),score.count(0),sum(score)])
for mode in ['second','first']:
    data=[]
    for r in rim:
        pos=next((k for k,m in enumerate(r) if m.base=='G3'),None)
        n=None
        if pos!=None and (pos==1 or mode=='first') and all(m.certain for m in r[:pos+1]):
            rest=r[pos+1:]; n=0
            for m in rest:
                if not m.certain:n=None;break
                if m.base!='G296':break
                n+=1
        data.append((r[0].ink,mid(angles(r)[0],angles(r)[-1]),n))
    test('rim-'+mode,data)
sites={int(r['segment']):r for r in c.rows(d/'replication/sites.tsv') if r['label']=='69v'}
for mode in ['second','first']:
    data=[]
    for spoke in c.rows(a/'translation/count/circle.tsv'):
        r=sites[int(spoke['seg'])]
        data.append((r['ink'].split()[0],float(spoke['angle']),int(r[mode]) if r[mode] else None))
    assert len(data)==28
    test('69v-'+mode,data)
table('predictions.tsv',obs,'test ink angle nearest predicted count')
table('rotations.tsv',scores,'test offset eligible exact total_absolute_error')
rows=[]
for tag in dict.fromkeys(t[0] for t in scores):
    tt=[t for t in scores if t[0]==tag]; w=tt[0]
    rows.append([tag,w[2],w[3],w[4],len(tt),sum(t[3]>=w[3] for t in tt),sum(t[4]<=w[4] for t in tt)])
table('placement.tsv',rows,'test eligible exact error shifts at_least_as_many_hits at_most_as_much_error')
allruns=[r for ll in B.values() for r in c.units(ll) if all(m.certain for m in r)]
dist=Counter(c.seq(r) for r in allruns)
other=Counter(c.seq(r) for r in allruns if r[0].scan!=124)
matches=[]
for label in labels:
    key=c.seq(label)
    matched=[r for r in rim if c.seq(r)==key and all(m.certain for m in r)]
    more=[r for r in allruns if c.seq(r)==key and r[0].scan!=124]
    matches.append([label[0].ink,' '.join(key),' '.join(str(r[0].ink) for r in matched),dist[key],other[key],' '.join(str(r[0].ink) for r in more)])
table('words.tsv',matches,'item strict exact_on_rim total outside_scan other_ink')

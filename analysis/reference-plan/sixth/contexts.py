from pathlib import Path
import sys,csv,itertools
from collections import Counter,defaultdict
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'translation'))
import corpus as c
B=c.pages()
def save(f,fields,rows):
 with open(d/(f+'.tsv'),'w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n'); w.writerow(fields.split());w.writerows(rows)
def meta(r):
    s=c.seq(r,False)
    prefix=int(s[:1]==('G1',))
    s=s[prefix:]
    if s in [('G87','G3')+('G296',)*n+('G64','G75') for n in (1,2)]:return (prefix,len(s)-4)
def key(r):
    return tuple(m.strict if m.base=='G13' else m.base for m in r)
def record(mode):
 for scan,ll in B.items():
  for line in ll:
   if not line or line[0].kind!='line':continue
   units=list(c.units([line],mode))
   for j,r in enumerate(units):
    if not meta(r):continue
    for extra in [0,1]:
     if j==0 or j+1+extra>=len(units):continue
     block=units[j-1:j+2+extra];ms=sum(block,[])
     if not all(q.certain and q.seg==ms[0].seg for q in ms):continue
     if mode=='index' and (not ms[0].before or not ms[-1].after):continue
     pre,n=meta(r)
     yield (pre,n,extra,block)
summary=[];al=[];long=[];many=[]
def info(x):
    pre,n,e,g=x;m=g[1][0];r=sum(g,[])
    return [m.scan,m.line,m.ink,pre,n,e,c.boxes(r),' / '.join(c.addr(z) for z in g),' / '.join(' '.join(c.seq(z)) for z in g)]
def book(block):
    return tuple(key(x) for x in block)
for mode in ['index','trial']:
 data=list(record(mode));al.extend([[mode,*info(z)] for z in data])
 for method in ['neither','both','mixed']:
  for orientation in [(1,2,0),(1,2,1),(2,1,1),(1,1,1),(2,2,1)]:
    one,two,extra=orientation
    x=[q for q in data if q[1:3]==(one,0)];y=[q for q in data if q[1:3]==(two,extra)]
    pairs=[]
    for u,v in itertools.product(x,y):
        if (u[0],v[0]) not in {'neither':[(0,0)],'both':[(1,1)],'mixed':[(0,1),(1,0)]}[method]:continue
        if key(u[3][-1])!=key(v[3][-1]):continue
        if {m.ink for z in u[3] for m in z}&{m.ink for z in v[3] for m in z}:continue
        i,j=book(u[3]),book(v[3])
        same=i[0]==j[0]
        rep=extra and (j[2] in (*i,*j[:2],j[-1]) or meta(v[3][2]) is not None)
        pairs.append((u,v,same,rep))
        if same:long.append([mode,method,*orientation,int(rep),*info(u),*info(v)])
    summary.append([mode,method,*orientation,len(pairs),sum(s for u,v,s,r in pairs),sum(s and not r for u,v,s,r in pairs),sum(s and not r and u[3][1][0].scan!=v[3][1][0].scan for u,v,s,r in pairs)])
    if not extra or mode!='index' or one==two:continue
    matched=defaultdict(set)
    for u,v,s,r in pairs:
        if not r:matched[key(v[3][2])].add((key(v[3][-1]),v[3][1][0].scan,v[3][1][0].ink))
    for k,values in matched.items():
        many.append([method,one,two,' '.join(k),len(set(i for i,s,v in values)),len(set(s for i,s,v in values)),len(values),' '.join(str(v) for i,s,v in sorted(values))])
head='scan row target prefix cups extra rectangle addresses assignments'
save('opportunities','mode '+head,al)
save('parallels','mode method short_count long_count insertion repeated '+' '.join(a+i for i in ['_s','_l'] for a in head.split()),long)
save('scores','mode method short_count long_count insertion same_right both_sides not_echo outside_scan_not_echo',summary)
save('recurrent','method short_count long_count middle distinct_right scans occurrences target_starts',many)

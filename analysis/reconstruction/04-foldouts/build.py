"""Run from the team directory after readers finish. Area counts are unions of source-pixel boxes."""
from pathlib import Path
import csv, re
from collections import defaultdict, Counter
import numpy as np
def load(path):return list(csv.DictReader(open(path)))
def write(name,fields,rows,sep=','):
 with open(name,'w') as f:
  w=csv.writer(f,delimiter=sep,lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
index={int(r['order']):r for r in load('sources/index.csv')}
parts={int(r['scan']):r['split'] for r in load('../10-checks/split.csv') if 135<=int(r['scan'])<=158}
panels={(int(r['scan']),r['panel']):tuple(int(r[k]) for k in ('left','top','right','bottom')) for r in load('sources/panels.csv')}
assigned=defaultdict(list)
for r in load('assignment.csv'):assigned[int(r['scan'])].append(r['reader'])
assert set(assigned)==set(index)=={n for n in parts if parts[n]=='development'}
schema='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
rows=[];raw=[];byline=defaultdict(list);counts=Counter();warnings=[];gaps=[];ledger=[];notes=[]
def warn(*args): warnings.append(' | '.join(map(str,args)))
for i in range(1,11):
 reader=f'{i:02}';d=Path('readers')/reader
 for batch in range(1,4):
  suffix='' if batch==1 else str(batch)
  source=d/f'spans{suffix}.tsv';note=d/f'report{suffix}.md'
  prompt=d/('assignment.md' if batch==1 else f'batch{batch}.md')
  if not (source.exists() and note.exists()):warn('pending',source);continue
  for link in re.findall(r'\]\(([^)]*)\)',note.read_text()):
   if not (d/link).is_file():warn('link',note,link)
  seen=set();n0=len(rows)
  with open(source) as f:
   data=csv.reader(f,delimiter='\t',quoting=csv.QUOTE_NONE);assert next(data)==schema.split(),source
   def corrected():
    for j,r in enumerate(data,2):
     if reader=='06' and batch==1 and j==34:
      fix=d/'correction.tsv'
      for jj,rr in enumerate(list(csv.reader(open(fix),delimiter='\t'))[1:],2):
       yield fix,jj,rr
     else:
      if reader=='05' and batch==1 and j>=75:
       assert r[:4]==['154','84v','05','B']
       r[3]='B.upper'
      yield source,j,r
   for origin,j,r in corrected():
    assert len(r)==13,(origin,j,r)
    n,p,a,line,order=r[:5];n=int(n)
    assert a==reader and reader in assigned[n],(source,j,r)
    seen.add((n,p));k=(n,p,a,batch,line)
    l,t,u,b=panels[n,p];x,y,X,Y=map(int,r[5:9]);q=index[n]
    assert 0<=x<X<=int(q['width']) and 0<=y<Y<=int(q['height']),(source,j)
    if not(l<=x<X<=u and t<=y<Y<=b):warn('panel crossing',source,j,r[:9])
    if r[11] and not byline[k]:warn('initial gap',source,j,r[:9])
    if r[11]:assert r[11].isdigit(),(source,j,r[11])
    if byline[k] and int(order)<=byline[k][-1][0]:warn('ordinal',source,j,k)
    byline[k].append((int(order),x,y,X,Y,r[11],j,len(rows)+2))
    rows.append(r);raw.append((len(rows)+1,batch,origin,j));counts[n,a,batch]+=1
  ledger.append([reader,'/root/r'+reader,'low','inherited','none',batch,prompt,'returned',source,note,len(rows)-n0])
  for n,p in panels:
   if reader in assigned[n] and (n,p) not in seen:warn('no spans',source,n,p)
paired=[]
for j,r in enumerate(rows,2):
 if int(r[2])%2==0:continue
 x,y,X,Y=map(int,r[5:9])
 for jj,rr in enumerate(rows,2):
  if rr[0]!=r[0] or int(rr[2])!=int(r[2])+1:continue
  l,t,u,b=map(int,rr[5:9])
  a=max(0,min(X,u)-max(x,l))*max(0,min(Y,b)-max(y,t))
  if a:paired.append([r[0],j,jj,a,(X-x)*(Y-y),(u-l)*(b-t)])
write('intersections.csv','scan odd_row even_row overlap_px odd_area even_area',paired)
write('ledger.csv','reader task effort model fork_turns batch assignment status spans report records',ledger)
write('spans.tsv',schema,rows,'\t')
write('origins.csv','merged_row batch source source_row',raw)
lines=[]
for k,v in byline.items():
 n,p,a,batch,line=k
 _,x,y,X,Y,g,_,_=zip(*v)
 dx=x[-1]+X[-1]-x[0]-X[0];dy=y[-1]+Y[-1]-y[0]-Y[0]
 lines.append([*k,min(x),min(y),max(X),max(Y),len(v),v[0][-1],v[-1][-1],sum(bool(h) for h in g),dx/2,dy/2])
 for prev,cur in zip(v,v[1:]):
  if cur[5]:
   gaps.append([*k,cur[7],prev[7],cur[5],(cur[1]+cur[3]-prev[1]-prev[3])/2,(cur[2]+cur[4]-prev[2]-prev[4])/2])
write('lines.csv','scan panel reader batch line x0 y0 x1 y1 records first_row last_row measured_gaps end_minus_start_x end_minus_start_y',lines)
write('gap-context.csv','scan panel reader batch line row preceding_row gap_px delta_midpoint_x delta_midpoint_y',gaps)
cov=[];panelcov=[];tiles=[]
for n,part in parts.items():
 if part!='development':
  cov.append([n,part,'excluded test']+['']*11);continue
 q=index[n];w,h=int(q['width']),int(q['height']);mask=np.zeros((h,w),np.uint8)
 aa=assigned[n];assert len(aa)==2
 for (scan,p,a,batch,line),v in byline.items():
  if scan==n:
   for _,x,y,X,Y,*_ in v:mask[y:Y,x:X]|=1<<aa.index(a)
 def stats(m):
  return [np.count_nonzero(m),np.count_nonzero(m==3),m.size-np.count_nonzero(m),m.size]
 area=stats(mask)
 for (scan,p),(l,t,u,b) in panels.items():
  if scan!=n:continue
  panelcov.append([n,p,l,t,u,b,*stats(mask[t:b,l:u])])
  for y in range(t,b,500):
   for x in range(l,u,500):
    X,Y=min(x+500,u),min(y+500,b)
    tiles.append([n,p,x,y,X,Y,*stats(mask[y:Y,x:X])])
 cov.append([n,part,'context inspected, detail partial',' '.join(p for scan,p in panels if scan==n),' '.join(aa),*[sum(counts[n,a,b] for a in aa) for b in (1,2,3)],*area,'../../../'+q['file'],' '.join(f'readers/{a}/report{s}.md' for a in aa for s in ('','2','3'))])
fields='boxed_px both_readers_px outside_boxes_px total_px'
write('coverage.csv','scan split status panels readers batch1 batch2 batch3 '+fields+' source reports',cov)
for name,table in [('panels',panelcov),('tiles',tiles)]:write(name+'-coverage.csv','scan panel x0 y0 x1 y1 '+fields,table)
print(len(rows),'spans',len(lines),'line IDs',len(gaps),'gap entries')
assert not warnings,warnings
assert len(set(tuple(r[:5]) for r in rows))==len(rows)
assert all((int(r[0])!=155 or int(r[5])>=100) and (int(r[0])!=157 or int(r[5])>=335) for r in rows)
assert len(ledger)==30
print('batches', [sum(r[-1] for r in ledger if r[5]==j) for j in (1,2,3)])
print('area',np.sum([r[8:12] for r in cov if r[1]=='development'],axis=0))
print('tiles',len(tiles),sum(r[6]==0 for r in tiles))
print('min boxes',min(r[6] for r in panelcov), min(r[7] for r in panelcov))
print('intersections',len(paired))

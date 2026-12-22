"""Preserve local cuts. Record geometry without voting, filling uncertain marks or projecting through gaps."""
from register import *
from itertools import chain
groups,targets,rr,files,tasks=collect()
write('ledger.csv','reader agent effort model context batch targets records measured_gaps gap_side positions notes raw execution',[list(row)+["reported"] for row in files])
write('assignment.csv','reader batch position target scan view',tasks)
write('targets.csv',' '.join(next(iter(targets.values())).keys()),[targets[k].values() for k in sorted(targets)])
fixed=[];keys=set();fields='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
for r in rr:
 w=targets[r['line'][:3]];s=int(w['scan']);assert r['scan']==str(s) and r['panel']==panel[s]
 assert list(r)==fields and None not in r.values() and r['status'] in {'ink','isolated','drawing','blank','unreadable','unfinished'},r
 key=(r['reader'],r['line'],int(r['order']))
 assert key not in keys,key
 keys.add(key)
 for k in ['x0','y0','x1','y1']:
  bound=int(w['crop_'+k]);a=int(r[k]);u=max(a,bound) if k.endswith('0') else min(a,bound)
  if u!=a:
   fixed.append([*key,k,a,u,'limited to inspected image']);r[k]=str(u)
 x,y,t,v=rect(r);assert x<t and y<v,r
write('bounds.csv','reader line order field reported shared reason',fixed)
with open('new-spans.tsv','w') as f:
 out=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');out.writeheader()
 out.writerows(sorted(rr,key=lambda r:(int(r['scan']),r['reader'],r['line'],int(r['order']))))
def ids(rs):return ' '.join(r['order'] for r in rs)
def support(rs):return ' '.join(f'{a}-{b}' for a,b in union((int(r['x0']),int(r['x1'])) for r in rs))
def comparable(a,b):
 x,y,t,v=rect(a);l,k,h,j=rect(b)
 return min(v,j)-max(y,k)>=.35*min(v-y,j-k) and abs(y+v-k-j)<=76
def ranges(rs):
 return ' '.join(f"{r['order']}@{r['y0']}-{r['y1']}" for r in rs)
def hit(rs,x,t):return [r for r in rs if int(r['x0'])<=x and int(r['x1'])>=t]
def open_regions(boxes,X,Y,T,V):
 stops=sorted({Y,V}|{max(Y,min(V,j)) for r in boxes for j in (r[1],r[3])})
 for y,b in zip(stops,stops[1:]):
  last=X
  for x,t in union((max(X,x),min(T,t)) for x,l,t,h in boxes if l<=y and h>=b and t>X and x<T)+[[T,T]]:
   if x>last:yield last,y,x,b
   last=t
runs=[];links=[];atoms=[];exceptions=[];border=[];summ=defaultdict(Counter)
anchored={(r['target'],r['line_a'],r['line_b']) for r in read('anchors.csv')}
for tid in sorted(targets):
 w=targets[tid];s=int(w['scan']);D=groups[tid];d1,d2=sorted(D);a=D[d1];b=D[d2];base=[s,panel[s],tid]
 X,Y,T,V=rect(w)
 for d,ls in D.items():
  for i,rs in ls.items():
   ink=seed(rs)
   runs.append([*base,d,i,*env(rs),len(rs),support(ink),support([r for r in rs if r['status']=='drawing']),support([r for r in rs if r['status']=='blank']),f"{d}/{tid[0]}.md"])
   for r in rs:
    typ=r['status'];summ[s][typ]+=1
    x,y,t,v=rect(r)
    if typ in ['unreadable','unfinished']:
     exceptions.append([*base,d,i,r['order'],typ,x,y,t,v,r['observed'],r['alternatives']])
    if typ in ['blank','drawing']:continue
    for side,point,low,hi,on in [('left',X,y,v,x==X),('right',T,y,v,t==T),('top',int(w['crop_y0']),x,t,y==int(w['crop_y0'])),('bottom',int(w['crop_y1']),x,t,v==int(w['crop_y1']))]:
     if on:border.append([*base,d,i,r['order'],side,point,low,hi,typ,f"{d}/{tid[0]}.md"])
 for i,j,score in match(a,b):
  ra=a.get(i,[]);rb=b.get(j,[])
  raw=ra+rb
  if not any(r['status'] not in ['blank','drawing'] for r in raw):continue
  label='landmark checked' if (tid,i,j) in anchored else 'geometric pairing' if score else 'one run only'
  idpair=[*base,d1,i,d2,j]
  links.append([*idpair,label,score,*env(raw),support(seed(ra)),support(seed(rb))]);summ[s][label]+=1
  cuts=sorted({X,T}|{int(r[k]) for r in raw for k in ('x0','x1')})
  for x,t in zip(cuts,cuts[1:]):
   p=hit(ra,x,t);q=hit(rb,x,t);m=p+q
   if not m:continue
   u=[r for r in p if r['status'] in ('ink','isolated')];v=[r for r in q if r['status'] in ('ink','isolated')]
   same=[(l,h) for l in u for h in v if comparable(l,h)]
   status='paired' if same else 'different heights' if u and v else 'single A' if u else 'single B' if v else 'no readable span'
   flags=' '.join(sorted(set(r['status'] for r in m)-{'ink','isolated'}))
   if status=='no readable span' and not any(r['status'] in ('unreadable','unfinished') for r in m):continue
   pairs=' '.join(f"{l['order']}/{h['order']}" for l,h in same)
   atoms.append([*idpair,x,t,status,ranges(p),ranges(q),pairs,flags])
write('runs.csv','scan panel target reader line x0 y0 x1 y1 records reported_x drawing_x blank_x notes',runs)
write('alignments.csv','scan panel target reader_a line_a reader_b line_b basis shared_support_px x0 y0 x1 y1 reported_a_x reported_b_x',links)
write('stretches.csv','scan panel target reader_a line_a reader_b line_b x0 x1 registration a_order_at_y b_order_at_y matching_orders other_status',atoms)
write('exceptions.csv','scan panel target reader line order status x0 y0 x1 y1 observed alternatives',exceptions)
write('edges.csv','scan panel target reader line order edge coordinate from to status notes',border)
regions=[];cov=[]
for s in sorted(split):
 if s not in dev:
  cov.append([s,'','excluded test','','','','','','','','','','','reserved for validator']);continue
 ws=[w for w in targets.values() if int(w['scan'])==s]
 rects=list(map(rect,ws));stats=summ[s];count=0
 for box in open_regions(rects,0,0,int(index[s]['width']),int(index[s]['height'])):
  regions.append([s,*box]);count+=1
 cov.append([s,panel[s],'partial',' '.join(sorted(w['id'] for w in ws)),stats['ink'],stats['isolated'],stats['unreadable'],stats['unfinished'],stats['landmark checked'],stats['geometric pairing'],stats['one run only'],sum(r[0]==s for r in border),count,'see queue.csv and reader notes'])
write('outside-targets.csv','scan x0 y0 x1 y1',regions)
write('coverage.csv','scan panel status targets ink isolated unreadable unfinished checked_pairs geometric_pairs unmatched_runs edge_hits outside_rectangles remaining',cov)
print('records',len(rr),'targets',len(targets),'readers x batches',len(files),'runs',len(runs),'changes',len(fixed))
print('statuses',Counter(r['status'] for r in rr),'alignments',Counter(r[7] for r in links),'x slices',Counter(r[9] for r in atoms))

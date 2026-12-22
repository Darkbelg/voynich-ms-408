"""Combine preserved independent reports. Never interpret box edges as ink or divisions."""
from prepare import *
from collections import defaultdict, Counter
import itertools
def readtab(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def rect(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
def union(pairs):
 a=[]
 for l,r in sorted(pairs):
  if a and l<=a[-1][1]:a[-1][1]=max(r,a[-1][1])
  else:a.append([l,r])
 return a
def complement(boxes,width,height):
 stops=sorted({0,height}|{v for _,y,_,b in boxes for v in (y,b)})
 for y,b in zip(stops,stops[1:]):
  ranges=union((x,t) for x,u,t,v in boxes if u<=y and v>=b)
  last=0
  for x,t in ranges+[[width,width]]:
   if x>last:yield last,y,x,b
   last=t
def envelope(rs):
 a,b,c,d=zip(*(rect(r) for r in rs));return min(a),min(b),max(c),max(d)
fields='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
assigned=defaultdict(list)
for r in rows('assignment.csv'):assigned['r'+r['reader']].append(int(r['scan']))
layout={int(r['scan']):r for r in readtab('layout.tsv')}
assert set(layout)==dev
records=defaultdict(list);lines=defaultdict(list);ledger=[];logs=[];edits=[];used=set();latest={}
for d,seq in assigned.items():
 counts=[];gaps=[];reports=[]
 for batch,sub in enumerate(['', 'batch2','batch3']+(['supplement'] if d in ('r05','r06') else []),1):
  p=Path(d)/sub
  cv=rows(p/'coverage.csv')
  assert sorted(int(c['scan']) for c in cv)==([28] if batch==4 else sorted(seq)),p
  for c in cv:
   assert len(c)==3 and None not in c and None not in c.values()
   if batch!=4:latest[d,int(c['scan'])]=c['remaining']
   logs.append([d,batch,c['scan'],c['examined'],c['remaining'],p/'notes.md',p/'spans.tsv',p/'coverage.csv'])
  reports.append(str(p/'notes.md'))
  rr=readtab(p/'spans.tsv');counts.append(len(rr))
  for i,r in enumerate(rr,2):
   assert list(r)==fields and None not in r.values(),(p,i,r)
   s=int(r['scan']);assert s in seq and r['reader']==d
   x,y,t,v=rect(r)
   assert 0<=x<t<=int(index[s]['width']) and 0<=y<v<=int(index[s]['height']),(p,i)
   if r['panel']!=panels[s]:
    assert d=='r04' and batch==1
    edits.append([p,i,s,'panel',r['panel'],panels[s]])
    r['panel']=panels[s]
   if d=='r02' and s==2 and r['line'] in ('M','B3-X'):
    edits.append([p,i,s,'omit',r['status'],'multirow bookplate overview'])
    continue
   if (d=='r08' and s==37 and x==0) or r['status']=='context':
    edits.append([p,i,s,'omit',r['status'],'other surface or context only'])
    continue
   if r['gap_px']:
    assert int(r['gap_px'])>=0
    gaps.append(f"{s}/{r['line']}/{r['order']}={r['gap_px']}")
   k=(s,d,r['line'],int(r['order']))
   assert k not in used,(p,k)
   used.add(k)
   records[s].append(r)
   lines[s,d,batch,r['line']].append(r)
  assert (p/'notes.md').stat().st_size>0
 if len(counts)==3:counts.append(0);reports.append('')
 ledger.append([d[1:],'/root/'+d,'low','none','inherited',' '.join(map(str,seq)),[11,24,28,42,53][(int(d[1:])-1)//2],'three batches and supplement returned' if counts[3] else 'three batches returned',*counts,'preceding, increasing x',' '.join(gaps) or 'all blank',*reports])
def save(name,header,values):
 with open(name,'w') as f:
  w=writer(f,header);w.writerows(values)
save('ledger.csv','reader agent effort fork_turns model sequence extra_scan status batch1_raw batch2_raw batch3_raw supplement_raw gap_convention measured_scan_line_order batch1 batch2 batch3 supplement',ledger)
save('readings.csv','reader batch scan examined remaining_at_batch notes spans coverage',logs)
save('changes.csv','folder raw_row scan action original shared',edits)
with open('spans.tsv','w') as f:
 w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writeheader()
 for s in sorted(records):w.writerows(records[s])
save('lines.csv','scan reader batch line x0 y0 x1 y1 spans x_intervals',([*key,*envelope(rr),len(rr),' '.join(f'{l}-{h}' for l,h in union((int(r['x0']),int(r['x1'])) for r in rr))] for key,rr in sorted(lines.items())))
areas=[];coverage=[];pairs=[]
for s in sorted(split):
 if s not in dev:
  coverage.append([s,'','excluded test','','','unseen','reserved for validator','','','','','','','','']);continue
 width,height=int(index[s]['width']),int(index[s]['height'])
 ds=[d for d,seq in assigned.items() if s in seq];assert len(ds)==2
 rr=records[s];area=[]
 for d in ds+['combined']:
  boxes=[rect(r) for r in rr if r['reader']==d or d=='combined']
  assert boxes
  other=0
  for x,y,t,v in complement(boxes,width,height):
   areas.append([s,d,x,y,t,v]);other+=(t-x)*(v-y)
  area.append(other)
 if s>2:
  for target in ['B2-M','B2-L']:
   a,b=[envelope(lines[s,d,2,target]) for d in ds]
   dx=min(a[2],b[2])-max(a[0],b[0]);dy=min(a[3],b[3])-max(a[1],b[1])
   pairs.append([s,target,ds[0],*a,ds[1],*b,max(0,dx),max(0,dy),'disjoint' if min(dx,dy)<=0 else 'overlap does not establish same row'])
 what='cover marks only, no clear row' if s==1 else 'lining and plate samples, obscured flap' if s==2 else 'selected runs, middle and lower included'
 todo='other scratches and wear unclassified' if s==1 else 'unmapped marks, plate, concealed areas unknown' if s==2 else 'untabulated runs, intervening contours, row joins and peripheral marks unresolved'
 coverage.append([s,panels[s],'partial',*ds,what,todo,layout[s]['approx_y_ranges'],len(rr),width*height,*area,*(latest[d,s] for d in ds)])
save('outside.csv','scan reader x0 y0 x1 y1',areas)
save('coverage.csv','scan panel status reader_a reader_b examined remaining approximate_band_y spans frame_px outside_a_px outside_b_px outside_both_px reader_a_remaining reader_b_remaining',coverage)
save('paired.csv','scan target a ax0 ay0 ax1 ay1 b bx0 by0 bx1 by1 shared_x_px shared_y_px geometry',pairs)
print('Rows by batch', [sum(q[i] for q in ledger) for i in [8,9,10,11]], 'shared',sum(map(len,records.values())),'lines',len(lines),'disjoint',[(a[0],a[1]) for a in pairs if a[-1]=='disjoint'])

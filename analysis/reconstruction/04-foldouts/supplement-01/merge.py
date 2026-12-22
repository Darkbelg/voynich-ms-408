"""From supplement-01, merges new rows only. Coordinates never snapped to guides."""
import csv,re,sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
def write(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter='\t' if p.endswith('tsv') else ',',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def read(p):return list(csv.DictReader(open(p),delimiter='\t' if p.endswith('tsv') else ','))
def box(row):return tuple(int(row[k]) for k in ('x0','y0','x1','y1'))
def env(a):
 x,y,u,v=zip(*a)
 return (min(x),min(y),max(u),max(v))
def drawbox(b):return ' '.join(map(str,b))
panels={(r['scan'],r['panel']):tuple(map(int,[r[x] for x in ('left','top','right','bottom')])) for r in read('sources/panels.csv')}
splits={r['scan']:r['split'] for r in read('../../10-checks/split.csv') if 135<=int(r['scan'])<=158}
inds={r['order']:r for r in read('sources/index.csv')}
pairs=defaultdict(list)
for r in read('../assignment.csv'):pairs[r['scan']].append(r['reader'])
assert set(inds)==set(pairs)=={n for n in splits if splits[n]=='development'}
schema='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'
old=defaultdict(list)
for r in read('../spans.tsv'):old[r['scan'],r['panel']].append(box(r))
new=defaultdict(list);runs=defaultdict(list);ledger=[];rows=[];links=[];errors=[];origins=[];interruptions=[]
def err(*a):errors.append(' '.join(map(str,a)))
for i in range(1,11):
 reader=f'{i:02}';d=Path('readers')/reader
 expected=[k for k in panels if reader in pairs[k[0]]]
 if not i%2:expected.reverse()
 for batch in 'ABCDE':
  tsv=d/f'spans-{batch}.tsv';note=d/f'report-{batch}.md';task=d/('task.md' if batch in 'AB' else 'next.md' if batch in 'CD' else 'last.md')
  if not tsv.exists() or not note.exists():err('pending',reader,batch);continue
  for url in re.findall(r'\]\(([^)]*)\)',note.read_text()):
   if not (d/url).is_file():err('link',note,url)
  data=read(str(tsv));seen=[]
  for j,r in enumerate(data,2):
   assert list(r)==schema.split(),(tsv,j,r)
   k=(r['scan'],r['panel']);a,b,c,e=box(r);l,t,u,v=panels[k]
   assert r['reader']==reader and k in expected
   if not (l<=a<c<=u and t<=b<e<=v):err('panel boundary',tsv,j,box(r),k)
   assert a<c and b<e and 0<=a<c<=int(inds[k[0]]['width']) and 0<=b<e<=int(inds[k[0]]['height'])
   if k[0]=='155':assert a>=100
   if k[0]=='157':assert a>=335
   if not r['line'].startswith(batch):err('prefix',tsv,j,r['line'])
   if k not in seen:seen.append(k)
   if r['observed'].strip('←→ ').lower() in ('gap','blank'):
    interruptions.append([tsv,j,*r.values()])
    continue
   group=(*k,reader,batch,r['line'])
   order=int(r['order']);g=r['gap_px']
   if g and (not g.isdigit() or not runs[group]):err('gap',tsv,j,g)
   if runs[group] and runs[group][-1][2]>=order:err('order',tsv,j,r['line'])
   rows.append(list(r.values()));num=len(rows)+1
   origins.append((num,tsv,j,batch,note))
   runs[group].append((num,box(r),order,g))
   new[k].append((num,reader,batch,r['line'],box(r)))
  if seen!=expected:err('sequence',reader,batch,seen)
  ledger.append([reader,'/root/r'+reader,'low','inherited','resumed',batch,task,' '.join('/'.join(k) for k in seen),tsv,note,len(data),'saved'])
print(*errors,sep='\n')
if errors:sys.exit(1)
assert len({tuple(r[:5]) for r in rows})==len(rows)
write('interruptions.tsv','source raw_row '+schema,interruptions)
write('ledger.csv','reader task effort model context batch assignment sequence raw report records status',ledger)
write('spans.tsv',schema,rows);write('origins.csv','row source raw_row batch report',origins)
lines=[];gaprows=[]
for k,v in runs.items():
 n,p,a,b,line=k
 lines.append([*k,*env([z[1] for z in v]),drawbox(v[0][1]),drawbox(v[-1][1]),len(v),' '.join(str(z[0]) for z in v),f'readers/{a}/report-{b}.md'])
 for prev,cur in zip(v,v[1:]):
  if cur[3]:
   gaprows.append([*k,prev[0],cur[0],cur[3],(sum(cur[1][::2])-sum(prev[1][::2]))/2,(sum(cur[1][1::2])-sum(prev[1][1::2]))/2])
write('runs.csv','scan panel reader batch line x0 y0 x1 y1 start_box end_box records span_rows report',lines)
write('gaps.csv','scan panel reader batch line preceding_row row gap_px midpoint_dx midpoint_dy',gaprows)
coverage=[];support=[];trace=[];guides=read('row-guides.csv')
for n in splits:
 if splits[n]!='development':coverage.append([n,'','excluded test']+['']*12);continue
 for k in [k for k in panels if k[0]==n]:
  p=k[1];r0,r1=pairs[n]
  # Footprints are leads only. Require substantial 2-D overlap to suggest a candidate counterpart.
  bounds=panels[k];l,t,u,v=bounds
  mask=np.zeros((v-t,u-l),np.uint8)
  for a,b,c,e in old[k]:mask[b-t:e-t,a-l:c-l]|=4
  for num,r,batch,line,(a,b,c,e) in new[k]:
   mask[b-t:e-t,a-l:c-l]|=1 if r==r0 else 2
  lookup=np.asarray([h[4] for h in new[k]],dtype=int)
  counter=Counter()
  for num,r,batch,line,(a,b,c,e) in new[k]:
   A,B,C,E=lookup.T
   ix=np.maximum(0,np.minimum(c,C)-np.maximum(a,A));iy=np.maximum(0,np.minimum(e,E)-np.maximum(b,B))
   possible=np.flatnonzero((ix*2>=np.minimum(C-A,c-a))&(iy*2>=np.minimum(E-B,e-b)))
   candidates=[new[k][i][0] for i in possible if new[k][i][1]!=r]
   # keep repeated coverage separate from a pairing, including revisits within this supplement
   repeats=[new[k][i][0] for i in possible if new[k][i][1]==r and new[k][i][0]<num and new[k][i][2]!=batch]
   status='paired footprint' if candidates else 'single footprint'
   counter[status]+=1
   past=np.count_nonzero(mask[b-t:e-t,a-l:c-l]&4)
   if past:counter['old']+=1
   support.append([num,n,p,r,batch,line,status,' '.join(map(str,candidates)),' '.join(map(str,repeats)),past])
  for g in guides:
   if (g['scan'],g['panel'])!=k:continue
   if g['near_dark_x']:
    x=int(g['near_dark_x']);y=int(g['near_dark_y']);m=mask[y-t,x-l]
    hits=[str(z[0]) for z in new[k] if z[4][0]<=x<z[4][2] and z[4][1]<=y<z[4][3]]
    state=['no new footprint here','only '+r0,'only '+r1,'both footprints here'][m&3]
    if m&4:state+=' / previous footprint'
    trace.append([*g.values(),state,' '.join(hits)])
  coverage.append([n,p,'partial',r0,r1,*[sum(z[2]==batch for z in new[k]) for batch in 'ABCDE'],counter['paired footprint'],counter['single footprint'],counter['old'],sum(1 for z in runs if z[:2]==k),'../../../../'+inds[n]['file']])
  # Reduced-size image with footprint marks. Geometry never used as classification of ink.
  rgb=Image.open('../../../../'+inds[n]['file']).crop(bounds).convert('RGB').resize(((u-l)//4,(v-t)//4))
  overlay=ImageDraw.Draw(rgb,'RGBA')
  for y in range(rgb.height):
   sample=mask[4*y,::4][:rgb.width]
   edges=np.r_[0,np.flatnonzero(np.diff(sample))+1,len(sample)]
   for start,stop in zip(edges,edges[1:]):
    code=int(sample[start])
    if code:overlay.line((int(start),y,int(stop-1),y),[(0,0,0,0),(210,68,0,106),(26,88,230,110),(0,173,110,110),(115,56,138,84),(207,67,0,125),(20,71,206,125),(0,130,103,130)][code])
  rgb.save(f'map/{n}-{p}.png')
write('coverage.csv','scan panel status odd even A B C D E paired_footprints single_footprints touch_previous runs source',coverage)
write('support.csv','row scan panel reader batch line status opposite_rows earlier_pass_same_reader previous_box_px',support)
write('guide-status.csv',' '.join(guides[0])+' point_status new_rows',trace)
print('Rows runs gaps',len(rows),len(lines),len(gaprows))
print(Counter(r[6] for r in support),Counter(r[-2] for r in trace))

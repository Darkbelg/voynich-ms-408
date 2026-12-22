"""Compile raw accounts in assignment order, preserving descriptions and gap fields."""
from pathlib import Path
import collections,csv
from review import routes,closest,accounts
metadata={r['order']:r for r in csv.DictReader(open('sources/index.csv'))}
guides=routes()
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
def write(path,fields,rows,sep=','):
 with open(path,'w',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter=sep,lineterminator='\n');w.writeheader();w.writerows(rows)
def match(box,crops):
 x,y,u,v=box
 def margin(c):
  l,t,r,b=crops[c];return min(x-l,y-t,r-u,b-v)
 if not crops:return '',None
 p=max(sorted(crops),key=margin)
 return p,margin(p)
combined=[];locations=[];byroute=collections.defaultdict(list);counts=collections.Counter()
for a in csv.DictReader(open('sources/pairs.csv')):
 reader=a['reader'];folder=Path('readers',reader)
 for name in ('first','second'):
  n=a[name];gs=guides[n]
  cropmap={p:tuple(map(int,p.stem.split('_')[1:])) for p in folder.glob(n+'_*.png') if 'context' not in p.name}
  lines=collections.defaultdict(list)
  for path,i,r in accounts(folder,n):
   assert list(r)==header,path
   lines[r['line']].append((path,i,r))
  for line,entries in lines.items():
   guide=closest([r for path,i,r in entries],gs)
   if reader=='06' and n=='148' and line in ('R13','R14','R15','R16','R17','R18'):
    guide='lower'+str(20-int(line[1:])).zfill(2)
   if reader=='06' and n=='147' and line in ('R26','R27','R28','R29','R30','R31'):
    guide='upper'+str(32-int(line[1:])).zfill(2)
   for path,i,r in entries:
     assert r['scan']==n and r['reader']==reader and r['panel']==metadata[n]['yale_label'],(path,i,r)
     b=tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
     crop,pad=match(b,cropmap)
     route=guide
     if n=='140' and route=='upper08' and (b[0]+b[2])/2<774:route='side01'
     combined.append(r)
     locations.append(dict(row=len(combined)+1,file=path,source_row=i,route=route,context_crop=crop,margin_px=pad))
     byroute[n,route,reader].append(r)
     counts[n,reader]+=1
write('spans.tsv',header,combined,'\t')
write('locations.csv','row file source_row route context_crop margin_px'.split(),locations)
result=[]
for n,gg in guides.items():
 for route,pts in gg.items():
  info=dict(scan=n,route=route,left_x=pts[0],left_y=pts[1],right_x=pts[2],right_y=pts[3])
  for side,rdr in zip('ab',('01','02') if n in ('139','140') else ('05','06')):
   records=byroute[n,route,rdr];info[side+'_reader']=rdr
   info[side+'_lines']='|'.join(dict.fromkeys(r['line'] for r in records))
   info[side+'_spans']=len(records)
   if records:
    info[side+'_x0']=min(int(r['x0']) for r in records);info[side+'_x1']=max(int(r['x1']) for r in records)
   else:info[side+'_x0']=info[side+'_x1']=''
  info['accounts']=sum(bool(info[side+'_spans']) for side in 'ab')
  if info['accounts']<2:print('check',info)
  result.append(info)
write('routes.csv',list(result[0]),result)
print(counts,len(combined),'rows,',len(result),'routes')

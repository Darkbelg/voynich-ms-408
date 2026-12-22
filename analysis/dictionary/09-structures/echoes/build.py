"""Join the outline inventory along consecutive guide windows. Select masked contests."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parent
sys.path.insert(0,str(E.parent/'recuts'))
from panels import *
from retrieval.build import describe
status={addr(r):r for r in read(D/'middles/start.csv',',')}
pr={addr(r):r for r in read(D/'outlines/observations.csv',',')}
review={addr(r):r for r in read(D/'recuts/observations.csv',',')}
groups=defaultdict(list)
bands=defaultdict(list)
def valid(k):
 c=pr[k]['profile']
 return c.endswith('K') and '?'not in c and not int(status[k]['exposure_warning'])
def write(name,items):
 with open(E/(name+'.csv'),'w')as f:
  w=csv.DictWriter(f,list(items[0]));w.writeheader();w.writerows(items)
def keys(r):return (r['scan'],r['left']),(r['scan'],r['right'])
allrows=[]
for r in read(D/'outlines/crossings.csv',','):
 n=int(r['scan']);a,b=(n,r['left']),(n,r['right'])
 if not valid(a)or not valid(b):continue
 assert n not in (2,207,208) and not any(g<=n<=g+5 for g in (37,83,127,145,178,195))
 code=pr[a]['profile'][:3]+pr[b]['profile'][:3]
 j=len(allrows)+1
 def conflict(k):return bool(pr[k]['second'] and pr[k]['second']!=pr[k]['profile'])
 def check(k):return review.get(k,{}).get('vote','')
 row=dict(id=j,scan=n,left=a[1],right=b[1],code=code,gap=int(r['gap']),second=int(bool(pr[a]['second']))+int(bool(pr[b]['second'])),conflict=int(conflict(a)or conflict(b)),wide1=check(a),wide2=check(b),open1=int(status[a]['coverage']=='open'),open2=int(status[b]['coverage']=='open'),link=f'../index.html#echo/{j}')
 groups[code].append(row);allrows.append(row)
 for t in (0,1):bands[t,code[t*3:t*3+3]].append(row)
for v in groups.values():
 scans=set(r['scan']for r in v)
 for r in v:r.update(scans=len(scans),instances=len(v))
write('pairs',allrows)
def summary(n):
 v=[r for r in allrows if n in (r['scan'],0)]
 on=[r for r in v if r['scans']>=2]
 return dict(scan=n,all_pairs=len(v),cross_page=len(on),types=len(set(r['code']for r in on)),windows=len({k for r in on for k in keys(r)}),unassigned=len({k for r in on for k in keys(r)if status[k]['coverage']=='open'}),conflicts=sum(r['conflict']for r in on),checked_again=sum(bool(r['wide1']or r['wide2'])for r in on))
write('scans',[summary(n)for n in range(1,214)])
print(summary(0),len(groups),flush=True)
rng=random.Random(408920)
def prepare():
 jobs=defaultdict(list);features={}
 for k in sorted({k for r in allrows for k in keys(r)}):jobs[boxes[k]['zone']].append(k)
 for z,ks in jobs.items():
  with Image.open(O/zones[z]['view'])as im:
   gray=im.convert('L')
   for k in ks:features[k]=describe(gray.crop(boxes[k]['uv']))
 return features
def select(F):
 order=allrows[:];rng.shuffle(order);used=set();queries=set()
 selected=[];targets=[]
 for j in range(80):
  t=j%2
  for r in order:
   n=r['scan'];base=set(keys(r))
   if (n,t)in queries or base&used:continue
   by=keys(r)[t];code=r['code'][t*3:t*3+3]
   if F[by]is None:continue
   choices=[v for v in bands[t,code] if abs(n-v['scan'])>=5 and not used.intersection(keys(v))and F[keys(v)[t]]is not None]
   if not choices:continue
   sim=lambda v:round(float(F[by]@F[keys(v)[t]]),5)
   best=max(choices,key=sim)
   others=[v for v in choices if v['scan']==best['scan']and not set(keys(best)).intersection(keys(v))]
   if not others:continue
   rival=rng.choice(others);a,b=(best,rival)if rng.randrange(2)else (rival,best)
   selected.append(dict(trial=j+1,visible='left'if not t else 'right',base=r['id'],A=a['id'],B=b['id'],nearest='A'if a==best else 'B',best=sim(best),other=sim(rival),link=f'../index.html#echoTest/{j+1}'))
   targets.append([keys(v)[1-t]for v in (r,a,b)])
   queries.add((n,t));used.update(base,*map(keys,[best,rival]));break
  else:raise ValueError(('not enough eligible',j))
 write('key',selected)
 return targets
def sheets(targets):
 jobs=defaultdict(list);pages={}
 for j,ks in enumerate(targets):
  for col,k in enumerate(ks):jobs[boxes[k]['zone']].append((j,col,k))
 for z,records in jobs.items():
  with Image.open(O/zones[z]['view'])as im:
   for j,col,k in records:
    patch=im.crop(boxes[k]['uv']).convert('RGB')
    s=min(1.7,452/patch.width,132/patch.height)
    patch=patch.resize((round(patch.width*s),round(patch.height*s)),Image.Resampling.LANCZOS)
    sheet=j//10+1
    if sheet not in pages:pages[sheet]=Image.new('RGB',(1440,1540),'#f4f1ea')
    page=pages[sheet];draw=ImageDraw.Draw(page)
    x=260+col*469;y=110+j%10*150
    page.paste(patch,(x-patch.width//2,y-patch.height//2))
    draw.text((x-8,10),('Base','A','B')[col],fill='black')
    draw.text((5,y-7),str(j+1),fill='black')
    draw.line([(0,y+74),(1440,y+74)],fill='#c0b9a2')
 for i,im in pages.items():im.save(E/f'sheets/{i}.png')
if __name__=='__main__':sheets(select(prepare()))


from collect import *
from random import Random
from itertools import combinations
H=C/'hidden'
def sample(rows):
 grouped=defaultdict(list)
 for r in rows:
  b=boxes[addr(r)]
  if r['why']or r['first'][2]not in 'HB'or r['second']not in ('',r['first']):continue
  if zones[b['zone']]['kind']!='box' or str(zones[b['zone']]['ccw'])not in ('0','0.0'):continue
  grouped[r['scan'],r['features']].append(r)
 cand=defaultdict(list)
 for (n,g),items in grouped.items():
  for a,b in combinations(items,2):
   if a['marked']==b['marked']:continue
   d=abs(int(a['width'])-int(b['width']))
   x,y,_,t=boxes[addr(a)]['b'];u,v,_,f=boxes[addr(b)]['b']
   if d<=40 and (abs(x-u)>=740 or abs((y+t)-(v+f))>=480):cand[int(n)].append((d,int(a['id']),int(b['id'])))
 rng=Random(408407);jobs=[]
 for n in sorted(cand):
  _,i,j=min(cand[n]);p=[i,j];rng.shuffle(p);jobs.append(p)
 rng.shuffle(jobs)
 return jobs
def prepare(rows):
 jobs=sample(rows);out=[]
 gap={(int(r['scan']),r['right']):int(r['gap'])for r in table(D/'outlines/crossings.csv')}
 for i,(l,r) in enumerate(jobs):
  sheet=i//5+1;at=i%5
  if not at:panels={m:Image.new('RGB',(730,1720),'#fbf8ee')for m in ('blind','open')}
  a,b=rows[l-1],rows[r-1]
  assert a['scan']==b['scan']and a['features']==b['features']
  def choose(x,y):return '?'if x is None or y is None or x==y else 'A'if x>y else 'B'
  def facing(side):
   def there(r):return rows[int(r[side])-1]['marked']or None if r[side] else None
   return choose(there(a),there(b))
  out.append(dict(trial=i+1,sheet=sheet,item=at+1,scan=a['scan'],section=a['section'],features=a['features'],A=l,B=r,hook=choose(a['marked'],b['marked']),width=choose(int(a['width']),int(b['width'])),space=choose(gap.get(addr(a)),gap.get(addr(b))),left=facing('left'),right=facing('right'),one='../'+a['link'],two='../'+b['link']))
  with Image.open(D/pages[int(a['scan'])-1]['file'])as inp:
   for j,q in enumerate([a,b]):
    x,y,_,v=boxes[addr(q)]['b'];y=(y+v)//2
    im=inp.crop((x-300,y-80,x+380,y+80)).convert('RGB')
    t=at*344+5+j*166
    for m,panel in panels.items():
     panel.paste(im,(44,t));pen=ImageDraw.Draw(panel)
     pen.text((4,t+72),str(i+1)+'AB'[j],fill='black')
     if m=='blind':pen.rectangle((314,t,454,t+159),fill='#526362')
     else:
      for u in (314,454):
       for h,sign in ((t,1),(t+159,-1)):pen.line((u,h,u,h+sign*15),fill='#c20a25',width=2)
  if at==4 or i==len(jobs)-1:
   for m,panel in panels.items():panel.save(H/m/f'{sheet}.png')
 write('hidden/key.csv',out)
 print(len(out),'comparisons in',sheet,'sheets')
if __name__=='__main__':prepare(table(C/'observations.csv'))

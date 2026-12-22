import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from panels import *
H=T/'angle'
pr={addr(r):r['profile']for r in read(D/'outlines/observations.csv',',')}
loc={addr(r):int(r['exposure_warning'])for r in read(T/'start.csv',',')}
pool=[]
for r in read(D/'outlines/crossings.csv',','):
 n=int(r['scan']);a,b=(n,r['left']),(n,r['right'])
 if pr[b][0]!='A'or loc[a]or loc[b]or n in (143,137,139,203,190):continue
 assert n not in (2,207,208)and not any(g<=n<=g+5 for g in (37,83,127,145,178,195))
 pool.append((n,a[1],b[1]))
rng=random.Random(408915);rng.shuffle(pool)
used=set();chosen=[]
for n,k,m in pool:
 b=boxes[n,k];z=b['zone'];row=z,b['guide']
 if row in used:continue
 used.add(row)
 c=boxes[n,m];l,t,r,d=b['uv'];x,y,a,v=c['uv']
 middle=(r+x)//2
 chosen.append(dict(scan=n,first=k,second=m,zone=z,mid=middle,y1=(t+d)//2,y2=(y+v)//2))
 if len(chosen)==480:break
chosen=chosen[:len(chosen)//20*20]
for side in ('left','right'):
 order=list(range(len(chosen)));rng.shuffle(order)
 for r,j in zip(chosen,order):r[side]=j+1
with open(H/'key.csv','w')as f:
 w=csv.DictWriter(f,list(chosen[0]));w.writeheader();w.writerows(chosen)
print(len(chosen),flush=True)
sheets={}
last=None
for r in sorted(chosen,key=lambda r:r['scan']):
 n=r['scan']
 if last!=n:
  with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
  last=n
 for side in ('left','right'):
  j=r[side]-1;sheet=j//20+1;i=j%20
  dest=side,sheet
  if dest not in sheets:sheets[dest]=Image.new('RGB',(924,1750),'#f8f6ef')
  page=sheets[dest];draw=ImageDraw.Draw(page)
  l=r['mid']-360*(side=='left');t=r['y1'if side=='left'else'y2']-68
  b=dict(zone=r['zone'],uv=[l,t,l+360,t+136])
  patch=tile(im,b,360,136,1.).crop((120,26,480,162)).resize((432,163),Image.Resampling.LANCZOS)
  x=26+462*(i//10);y=i%10*175+4
  page.paste(patch,(x,y));draw.text((x-25,y+75),str(i+1),fill='#1d211d')
  for a in (x-4,x+432):draw.line([(a,y+81),(a+3,y+81)],fill='#bc1203',width=3)
for (side,j),img in sheets.items():img.save(H/side/f'{j}.jpg',quality=96,subsampling=0)


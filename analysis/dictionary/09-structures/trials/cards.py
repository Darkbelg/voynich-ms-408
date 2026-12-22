import sys,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from PIL import Image,ImageDraw
T=D/'trials'
def dev(n):return not any(a<=n<=a+5 for a in (37,83,127,145,178,195))
maps=json.loads((T/'maps.json').read_text())
zones={z['id']:z for p in pages for z in p['regions']}
def eligible(w0,w1,h0,h1):
 for n in range(1,214):
  if not dev(n):continue
  for r in maps[str(n)]:
   if not r.get('zone'):continue
   z=zones[r['zone']]
   x,y,u,v=r['uv']
   if z['kind']=='box' and z['state']=='inspected' and not z['duplicate'] and w0<=u-x<=w1 and h0<=v-y<=h1:
    yield (n,r['id']),r
def width(r):
 x,y,u,v=r['uv'];return u-x
def height(r):
 x,y,u,v=r['uv'];return v-y
def separate(a,b):
 x,y,u,v=a['b'];l,t,r,d=b['b']
 return u<=l or r<=x or v<=t or d<=y
def deck():
 raw=(T/'ranking.js').read_text()
 keys=[tuple(k) for k in json.loads(raw.split('const keys = ')[1].split(';')[0])]
 hits=[json.loads(line.rstrip(',')) for line in raw.split('const rows = [\n')[1].split('];')[0].splitlines()]
 pool=dict(eligible(110,300,42,125));choices=defaultdict(list);rng=random.Random(408)
 for k,vals in zip(keys,hits):
  if k not in pool:continue
  for v in vals:
   j=keys[v//10001]
   if j in pool and abs(k[0]-j[0])>=5:
    choices[k[0]].append((v%10001,k,j));break
 cases=[]
 for n in range(4,206,3):
  if not dev(n):continue
  if not choices[n]:print('no query',n);continue
  score,k,j=max(choices[n]);q=pool[k]
  others=[a for a,r in pool.items() if a[0]==j[0] and separate(r,pool[j])]
  if not others:print('no control',n);continue
  c=min(others,key=lambda a:(abs(width(pool[a])-width(q)),abs(height(pool[a])-height(q))))
  pair=[j,c];rng.shuffle(pair)
  ws=[abs(width(pool[a])-width(q)) for a in pair]
  cases.append([len(cases)+1,*k,*pair[0],*pair[1],'AB'[pair.index(j)],'T' if ws[0]==ws[1] else 'AB'[ws.index(min(ws))],score])
 with open(T/'key.csv','w') as f:
  o=csv.writer(f);o.writerow('id scan query a_scan a b_scan b rank width similarity'.split());o.writerows(cases)
 for i,row in enumerate(cases):
  if i%9==0:
   im=Image.new('RGB',(1020,9*140),'#f8f6ee');d=ImageDraw.Draw(im)
  y=i%9*140
  d.text((3,y+63),str(i+1),fill='black')
  for l in range(3):
   r=pool[tuple(row[1+2*l:3+2*l])]
   with Image.open(A/zones[r['zone']]['view']) as src:
    tile=src.crop(r['uv']);x=40+l*327
    d.text((x-14,y+60),'QAB'[l],fill='black')
    im.paste(tile,(x+(300-tile.width)//2,y+(140-tile.height)//2))
  if i%9==8 or i+1==len(cases):im.crop((0,0,1020,y+140)).save(T/f'panel{i//9}.png')
 print(len(cases))
if __name__=='__main__':deck()

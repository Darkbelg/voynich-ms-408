from pathlib import Path
import sys,random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from PIL import Image,ImageDraw
T=D/'outlines'
maps=json.load(open(D/'maps.json'))
prior={(r['scan'],r['box'])for r in read(D/'turns/observations.csv',',')}
allrows=read(T/'start.csv',',')
status={(r['scan'],r['box']):r for r in allrows}
reasons=Counter()
queue=[]
for p in pages:
 n=p['n']
 def order(b):
  x,y,u,v=b['b']
  return (b.get('zone',''),b.get('line',''),b.get('uv',b['b'])[0],y)
 for b in sorted(maps[str(n)],key=order):
  key=str(n),b['id']
  r=status[key]
  why='covered' if r['coverage']!='open' else 'reserve' if any(k<=n<=k+5 for k in (37,83,127,145,178,195)) else 'warning' if int(r['exposure_warning']) else 'control' if n in (2,207,208) else 'turned' if key in prior else 'read'
  reasons[why]+=1
  if why=='read':queue.append((p,b))
print(len(queue),reasons,flush=True)
rows=[];last=None
for i,(p,b) in enumerate(queue):
 n=p['n'];sheet=i//30+1
 if n!=last:
  if last:im.close()
  im=Image.open(D/p['file']);last=n
 if i%30==0:
  page=Image.new('RGB',(1120,1950),'#faf7ed')
  draw=ImageDraw.Draw(page)
 x,y,u,v=b['b'];w,h=u-x,v-y
 scale=min(1.,420/w,101/h)
 a,c=round(256/scale),round(63/scale)
 cx,cy=(x+u)//2,(y+v)//2
 tile=im.crop((cx-a,cy-c,cx+a,cy+c))
 if scale!=1:tile=tile.resize((512,126))
 l,t=(i%30//15)*560+36,(i%15)*130+2
 page.paste(tile,(l,t));draw.text((l-30,t+55),str(i%30+1),fill='#171a15')
 for d in (-1,1):
  for e in (-1,1):
   px,py=l+256+d*(round(w*scale/2)+2),t+63+e*(round(h*scale/2)+2)
   draw.line([(px-d*8,py),(px,py),(px,py-e*8)],fill='#ce1111',width=2)
 rows.append([sheet,i%30+1,n,b['id'],x,y,u,v,round(scale,4),f'../index.html#map/{n}/{b["id"]}'])
 if (i+1)%30==0 or i+1==len(queue):
  page.save(T/f'sheets/{sheet}.jpg',quality=96,subsampling=0)
  if sheet%100==0:print(sheet,flush=True)
with open(T/'key.csv','w') as f:
 out=csv.writer(f);out.writerow('sheet item scan box x0 y0 x1 y1 scale link'.split());out.writerows(rows)
audit=list(range(5,sheet+1,10));random.Random(40870).shuffle(audit)
(T/'audit.txt').write_text(' '.join(map(str,audit))+'\n')
print(sheet,flush=True)

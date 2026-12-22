import sys,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pairing import *
from PIL import Image,ImageDraw
C=T/'contact'
a=read(T/'crossings.csv',',')
allboxes={(int(n),r['id']):r for n,bs in maps.items()for r in bs}
leads=[(18,'G39.1'),(54,'G11.1'),(69,'G15.1'),(69,'G15.3'),(104,'G3.5'),(116,'G27.5'),(119,'G14.3')]
def key(r):return int(r['scan']),r['left']
rng=random.Random(40898)
high=[r for r in a if int(r['strength'])>=10]
control=rng.sample([r for r in a if int(r['strength'])<10 and key(r)not in leads],36)
cases=[(*key(r),'path')for r in high]+[(*k,'reader')for k in leads]+[(*key(r),'random')for r in control]
rng.shuffle(cases)
assert len(set((n,b)for n,b,v in cases))==len(cases)==79
lookup={key(r):r for r in a}
sheets=[Image.new('RGB',(1400,1490),'#faf7ed')for _ in range(8)]
rows=[]
for j,(n,k,how)in sorted(enumerate(cases),key=lambda q:q[1][0]):
 other=k.split('.')[0]+'.'+str(int(k.split('.')[1])+1)
 b,c=[allboxes[n,i]for i in [k,other]]
 r=lookup.get((n,k),{})
 x,u=b['b'][2],c['b'][0];cx=(x+u)//2;cy=sum(b['b'][1::2]+c['b'][1::2])//4
 rect=(cx-164,cy-74,cx+164,cy+74)
 with Image.open(D/pages[n-1]['file'])as im:tile=im.crop(rect).resize((656,296))
 draw=ImageDraw.Draw(tile)
 for v in (x,u):
  pos=328+2*(v-cx)
  for t in (1,-1):draw.line([(pos,148+t*82),(pos,148+t*58)],fill='#ce1111',width=2)
 sheet=sheets[j//10];l,t=j%10//5*700,j%5*298
 ImageDraw.Draw(sheet).text((l+3,t+140),str(j+1),fill='#171a15');sheet.paste(tile,(l+40,t))
 boundary=int(min(int(r['y']),regs[r['zone']]['h']-int(r['y']))<30)if r else ''
 rows.append([j+1,n,k,other,how,r.get('strength',''),boundary,x,u,cy,*rect])
for i,s in enumerate(sheets):s.save(C/f'p{i+1}.png')
with open(C/'key.csv','w')as f:
 w=csv.writer(f);w.writerow('item scan left right selection strength boundary x u y x0 y0 x1 y1'.split());w.writerows(sorted(rows))

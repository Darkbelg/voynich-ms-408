from pathlib import Path
import sys,random
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from build_maps import *
from PIL import Image,ImageDraw
T=Path(__file__).resolve().parent
items=[]
for tag in 'abcdef':
 for r in read(T/f'{tag}.tsv','\t'):
  n,row,x,u,y=[int(r[k])for k in ('scan','row','x','u','y')]
  assert 3<=row<=8 and x<u and r['note'] and None not in r,r
  items.append((n,row,x,u,y,r['note'],tag))
assert items==sorted(items)
assert sorted({s[0]for s in items})==[30,60,70,95,138,142,143,144,184,187,194,202]
assert max(Counter(s[:2]for s in items).values())<=8
assert len(set(i[:3]for i in items))==len(items)
ids=[];im=None;last=None
for side in ('left','right'):
 order=list(range(1,len(items)+1))
 random.Random('408light'+side).shuffle(order)
 ids.append(order)
 sheets=[Image.new('RGB',(1410,1540),'#faf7ed') for _ in range((len(items)+41)//42)]
 for (n,row,x,u,y,*_),idx in zip(items,order):
  if n!=last:
   if im:im.close()
   im=Image.open(D/pages[n-1]['file']);last=n
  a=x-96 if side=='left'else u-6
  assert x+6<u-6
  cut=im.crop((a,y-50,a+102,y+50)).resize((204,200))
  i=idx-1;page=sheets[i//42];l=i%6*235+15;t=i%42//6*220+18
  page.paste(cut,(l,t));draw=ImageDraw.Draw(page)
  draw.text((l+77,t-16),str(idx),fill='#121e23')
  e=l+204 if side=='left'else l-11
  draw.line((e,t+100,e+10,t+100),fill='#ce1111',width=2)
 for i,p in enumerate(sheets,1):p.save(T/f'{side}{i}.png')
with open(T/'key.csv','w')as f:
 w=csv.writer(f);w.writerow('site scan row x u y note locator left right'.split())
 for j,(r,a,b) in enumerate(zip(items,*ids),1):w.writerow([j,*r,a,b])
print(len(items),len(sheets),Counter(i[0]for i in items))

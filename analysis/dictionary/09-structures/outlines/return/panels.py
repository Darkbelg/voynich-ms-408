from pathlib import Path
import sys, random
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from build_maps import *
from PIL import Image,ImageDraw
T=Path(__file__).resolve().parent
items=[]
for tag in 'abcd':
 for r in read(T/f'l{tag}.tsv','\t'):
  n,row,x,y=[int(r[k])for k in ('scan','row','x','y')]
  assert 1<=row<=8
  items.append((n,row,x,y,r['note'],tag))
assert items==sorted(items)
assert sorted({s[0]for s in items})==[135,136,137,185,186,189,190,192]
assert max(Counter(s[:2]for s in items).values())<=6
ids=[];im=None;last=None
for side,start,end in [('left',-85,-4),('right',4,86)]:
 order=list(range(1,len(items)+1))
 random.Random('408'+side).shuffle(order)
 ids.append(order)
 sheets=[Image.new('RGB',(1260,1470),'#faf7ed') for _ in range((len(items)+41)//42)]
 for (n,row,x,y,*_),idx in zip(items,order):
  if n!=last:
   if im:im.close()
   im=Image.open(D/pages[n-1]['file']);last=n
  cut=im.crop((x+start,y-24,x+end,y+67)).resize(((end-start)*2,182))
  i=idx-1;page=sheets[i//42];a=i%6*210+20;b=i%42//6*210+22
  page.paste(cut,(a,b))
  draw=ImageDraw.Draw(page);draw.text((a+64,b-18),str(idx),fill='#121e23')
  if side=='left':
   for j in (7,31):draw.line((a+163,b+48+j*2,a+172,b+48+j*2),fill='#ce1111',width=2)
 for i,p in enumerate(sheets,1):p.save(T/f'{side}{i}.png')
with open(T/'key.csv','w')as f:
 w=csv.writer(f);w.writerow('site scan row x y note locator left right'.split())
 for j,(r,a,b) in enumerate(zip(items,*ids),1):w.writerow([j,*r,a,b])
print(len(items),len(sheets))

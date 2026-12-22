from pathlib import Path
import csv,random,json
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
A=D/'../../08-concordance'
p=json.loads((A/'atlas.js').read_text()[12:-2])
seq=[(n,z)for n in [158,175,176] for z in p[n-1]['regions'] if z['kind']=='box' and z['state']=='inspected' and z['turn'] is not None and 120<=z['w']<=425 and 55<=z['h']<=210 and z['runs']>=3 and (n!=158 or 45<z['turn']<315)]
rand=random.Random(408133);rand.shuffle(seq)
with open(D/'key.csv','w') as f:
 out=csv.writer(f);out.writerow('id scan zone ccw flip x0 y0 x1 y1'.split())
 for j,(n,z) in enumerate(seq):
  turn=rand.randrange(2)*180
  if j%15==0:
   canvas=Image.new('RGB',(1320,1200),'#faf7ed')
   draw=ImageDraw.Draw(canvas)
  x,y=440*(j%3),240*(j%15//3)
  im=Image.open(A/z['view']).rotate(turn)
  canvas.paste(im,(x+(440-im.width)//2,y+20+(215-im.height)//2))
  draw.text((x+15,y+4),str(j+1),fill='black')
  out.writerow([j+1,n,z['id'],z['turn'],turn,*z['b']])
  if j%15==14 or j+1==len(seq):canvas.save(D/f'view{j//15+1}.png')

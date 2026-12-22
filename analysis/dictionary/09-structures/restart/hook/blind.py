from PIL import Image,ImageDraw
from pathlib import Path
import csv,random
D=Path(__file__).resolve().parent
data=[]
for src in ['check/l','l1','l2']:
 for r in csv.DictReader(open(D.parent/(src+'.tsv')),delimiter='\t'):
  n,i,x,y=[int(r[k])for k in ('scan','row','x','y')]
  if n==189 or i==1:continue
  with Image.open(D.parent/('check' if n<189 else '.')/f'l{n}.png') as im:
   data.append((n,i,im.crop((x-20,y-52,x+119,y+58))))
random.Random(2294).shuffle(data)
with open(D/'key.csv','w') as f:
 for j,(n,i,im) in enumerate(data):
  if j%30==0:
   canvas=Image.new('RGB',(960,710),'#eeeae1')
   draw=ImageDraw.Draw(canvas)
  x,y=160*(j%6)+8,(j%30//6)*142+22
  canvas.paste(im,(x,y))
  draw.text((x+44,y-17),str(j+1),fill='black')
  draw.line((x-6,y+52,x-1,y+52),fill='red',width=3)
  f.write(f'{j+1},{n},{i}\n')
  if j%30==29:canvas.save(D/f'card{j//30+1}.png')

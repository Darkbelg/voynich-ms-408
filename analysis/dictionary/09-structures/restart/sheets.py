from PIL import Image,ImageDraw
from pathlib import Path
import csv
D=Path(__file__).resolve().parent
sc=list(csv.DictReader(open(D/'../../../../index.csv')))
def read(t):
 return {(int(r['scan']),int(r['row'])):r for i in [1,2] for r in csv.DictReader(open(D/f'{t}{i}.tsv'),delimiter='\t')}
left,right=read('l'),read('r')
for n in sorted(set(n for n,i in left)):
 im=Image.open(D/'../../../..'/sc[n-1]['file'])
 w=im.width
 im=im.crop((0,0,w,1470)).resize((1000,round(1470*1000/w)))
 draw=ImageDraw.Draw(im)
 for i in range(1,17):
  l,r=left[n,i],right[n,i]
  for x,y in [(int(l['x'])-55,int(l['y'])),(w//2+int(r['x'])+8,int(r['y']))]:
   draw.text((x*1000/w,y*1000/w-7),str(i),fill='red',stroke_width=1,stroke_fill='white')
 draw.text((12,4),str(n),fill='white',stroke_width=1,stroke_fill='black')
 im.save(D/f'{n}.jpg',quality=90)

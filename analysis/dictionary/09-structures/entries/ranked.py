from pathlib import Path
import json
from PIL import Image,ImageDraw
D=Path(__file__).resolve().parent
rank=json.loads((D/'ranked.json').read_text())
m=json.loads((D/'../maps.json').read_text())
p=json.loads((D/'../../08-concordance/atlas.js').read_text()[12:-2])
out=Image.new('RGB',(1400,6*200),'#f8f6ee')
draw=ImageDraw.Draw(out)
for i,(n,r,_) in enumerate(rank):
 b=next(t for t in m[str(n)] if t['id']==r)['b']
 x,y,u,v=b
 print(n,r,b)
 with Image.open(D/'..'/p[n-1]['file']) as im:
  a,c=(x+u)//2-345,(y+v)//2-87
  X,Y=700*(i%2),200*(i//2)+22
  out.paste(im.crop((a,c,a+690,c+174)),(X,Y))
  draw.text((X,Y-18),str(n)+'  '+r,fill='black')
  draw.rectangle((X+x-a,Y+y-c,X+u-a,Y+v-c),outline='#a43d22',width=2)
out.save(D/'ranked.jpg',quality=93)

import csv
from pathlib import Path
from PIL import Image,ImageDraw
out=Path(__file__).parent
for n,x,y,w,h,t in [(130,4100,1070,410,690,90),(131,3270,960,550,1630,90)]:
 im=Image.open(next(Path('images').glob(str(n)+'_*.tif')))
 d=ImageDraw.Draw(im)
 for r in csv.DictReader(open(out/'../../08-concordance/mapping/groups.csv')):
  if int(r['scan'])!=n:continue
  a,b,c,e=[int(r[k]) for k in ('x0','y0','x1','y1')]
  d.rectangle((a,b,c-1,e-1),outline='#a326a3' if r['box'][0]=='M' else '#1262b2',width=3)
 im.crop((x,y,x+w,y+h)).rotate(-t,expand=True).save(out/f'seam{n}.jpg',quality=96)
 im.thumbnail((2100,1150));im.save(out/f'map{n}.jpg',quality=94)

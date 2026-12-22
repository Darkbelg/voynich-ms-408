import csv,sys
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
src=Path('../../../../..')
font=ImageFont.load_default(size=16)
for n in [127,128]:
 if len(sys.argv)>1 and n!=int(sys.argv[1]):continue
 f=next((src/'images').glob(str(n)+'_*.tif'))
 im=Image.open(f).convert('RGB')
 d=ImageDraw.Draw(im)
 with open('../../../08-concordance/mapping/groups.csv') as rows:
  for a in csv.DictReader(rows):
   if a['scan']!=str(n):continue
   l,t,r,b=[int(a[k]) for k in ('x0','y0','x1','y1')]
   if len(sys.argv)==7 and sys.argv[6]=='raw':continue
   d.rectangle((l,t,r-1,b-1),outline='#036dfc',width=2)
   d.text((l,t-17),a['box'][1:],font=font,fill='#031b65',stroke_width=1,stroke_fill='#ffffff')
 if len(sys.argv)==1: 
  im.thumbnail((1650,1650)); im.save(str(n)+'.jpg',quality=90)
 else:
  im.crop(list(map(int,sys.argv[2:6]))).save('block.jpg',quality=94)

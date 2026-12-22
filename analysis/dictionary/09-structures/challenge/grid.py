from PIL import Image,ImageDraw
from pathlib import Path
for n,cs in [(130,[(1430,1410),(3190,1400),(5100,1400),(7020,1450)]),(131,[(2260,1760),(4580,1760)])]:
 im=Image.open(next(Path('images').glob(str(n)+'_*.tif')))
 for i,(x,y) in enumerate(cs):
  r=1000 if n==130 else 1310
  b=im.crop((x-r,y-r,x+r,y+r)).resize((900,900))
  d=ImageDraw.Draw(b)
  for a in range(0,901,50):
   for j in range(0,901,50): d.point((a,j),'red')
   for j in [40,450,860]:
    d.text((a,j),str(a),'#bd1740');d.text((j,a),str(a),'#bd1740')
  b.save(Path(__file__).parent/(str(n)+str(i)+'.jpg'),quality=95)

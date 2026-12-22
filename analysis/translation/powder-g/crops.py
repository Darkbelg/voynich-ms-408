from pathlib import Path
from PIL import Image
import csv,hashlib
D=Path(__file__).resolve().parent
R=D.parents[2]
S={int(s['order']):s for s in csv.DictReader((R/'index.csv').open())}
areas={178:(5275,1975,5590,2100),189:(1780,3130,2230,3270),155:(1290,1310,1770,1460)}
checks={178:(5347,1981,5519,2072),189:(1902,3159,2196,3249),155:(1328,1340,1518,1434)}
extra={178:(5195,1892,5710,2140),189:(1750,3120,2320,3290),155:(1250,1270,1795,1450)}
finer={178:(5320,1925,5520,2023),189:(1810,3130,2005,3240),155:(1530,1310,1718,1420)}
if __name__=='__main__':
 for n,(x,y,X,Y) in areas.items():
  p=R/S[n]['file']
  assert hashlib.sha256(p.read_bytes()).hexdigest()==S[n]['sha256']
  with Image.open(p) as original:
   for name,box,factor in [('finer',finer[n],6),('extra',extra[n],3),('check',checks[n],5 if n==189 else 7),('detail',(x,y,X,Y),4 if n==178 else 3),('context',(x-390,y-250,X+390,Y+250),1),('line',(x-155,y-20,X+155,Y+20),2)]:
    im=original.crop(box)
    im.resize((im.width*factor,im.height*factor),Image.Resampling.NEAREST).save(D/(name+str(n)+'.png'))

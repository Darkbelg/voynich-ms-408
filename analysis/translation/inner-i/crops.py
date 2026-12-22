"""Reproduce views from the original ordinary colour images. Angles clockwise."""
import csv,hashlib
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent
R=D.parents[2]
S={int(s['order']):s for s in csv.DictReader((R/'index.csv').open())}
areas={43:(300,505,725,705),127:(1430,2680,1685,2950),130:(5370,1500,5580,1735),131:(1210,1510,1450,1770),172:(1250,610,1600,800)}
contexts={43:(70,200,1320,930),127:(830,2200,2190,3330),130:(4740,1010,6000,2200),131:(685,1060,1950,2180),172:(800,300,2065,1130)}
more=[
 (43,'line',(260,457,2540,745),1,0),(172,'line',(100,540,2730,870),1,0),
 (127,'wheel',(150,200,3770,3380),0.34,0),
 (130,'wheel',(3900,260,6210,2740),0.5,0),
 (131,'wheel',(680,260,3870,3310),0.37,0),
 (127,'end',(1440,2723,1540,2840),8,165),
 (130,'end',(5395,1625,5496,1715),9,243),
 (131,'end',(1280,1520,1405,1642),8,90),
 (43,'upper',(340,480,834,574),3,0),(43,'lower',(306,634,868,774),3,0),
 (172,'upper',(1120,575,1740,689),3,0),
 (43,'wide',(290,420,1080,789),2,0),(172,'wide',(1120,525,1830,911),2,0),
 (43,'mid',(328,536,729,652),4,0),(172,'mid',(1250,637,1570,772),5,0),
 (127,'read',(1440,2740,1647,2900),6,159),
 (130,'read',(5402,1549,5530,1708),7,245),
 (131,'read',(1255,1532,1396,1730),7,94),
 (127,'strip',(1150,2600,1830,3040),2,159),
 (130,'strip',(5175,1350,5660,1910),2,245),
 (131,'strip',(1040,1340,1540,1950),2,90)]
if __name__=='__main__':
 for n,b in areas.items():
  path=R/S[n]['file']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==S[n]['sha256']
  with Image.open(path) as src:
   for which,name,box,m,turn in [(n,'context',contexts[n],1,0),(n,'site',b,3 if n in (43,172) else 4,0)]+more:
    if which!=n:continue
    im=src.crop(box)
    im=im.resize((int(im.width*m),int(im.height*m)),Image.Resampling.NEAREST if m>=1 else Image.Resampling.BICUBIC)
    if turn:im=im.rotate(-turn,Image.Resampling.NEAREST,expand=True)
    im.save(D/(name+str(n)+'.png'))

from overview import src
from pathlib import Path
src=src+[Path('originals/urb-1r.jpg'),Path('originals/urb-63r.jpg')]
# centre x, upper y, lower y, 3 approximate centres at the centre x, approximate body
params=[
 (1344,1838,2020,[1880,1944,1999],18),
 (1372,1868,2090,[1933,1995,2060],18),
 (1350,526,767,[610,668,728],18),
 (415,246,350,[272,305,335],9),
 (2405,450,629,[479,542,600],15),
 (569,125,198,[148,172,196],10),
 (154,58,81,[61,68,76],3),
 (460,794,1009,[845,904,975],12),
 (400,196,281,[211,238,265],11),
 (575,491,628,[518,559,603],15),
 (649,345,478,[370,410,453],12)]
if __name__=='__main__':
 import numpy as np
 from PIL import Image,ImageOps
 for i,(p,(x,t,b,ys,h)) in enumerate(zip(src,params)):
  a=Image.open(p).convert("L").crop((x-17*h,t,x+17*h,b))
  a=np.asarray(ImageOps.autocontrast(a,cutoff=(1,3)))
  d=(a<140).mean(axis=1)
  print(i,p.name,'\n',' '.join('%s:%d'%(j+t,100*v) for j,v in enumerate(d) if v>=0.5*d.max()))

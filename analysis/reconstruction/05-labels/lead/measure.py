from PIL import Image
from pathlib import Path
import numpy as np
windows=[(175,665,520,835,565,716),(175,382,816,930,866,766),(175,505,1498,1120,1536,747),(175,512,1498,1110,1536,936),(175,451,2236,1050,2268,578),(181,555,1153,1512,1198,865),(181,550,1155,1512,1198,1060),(181,1550,1192,2170,1230,1930),(181,1750,515,1925,545,1815)]
for s,l,t,r,b,c in windows:
 for f in Path('.').glob(str(s)+'_*.png'):
  _,x,y,X,Y=map(int,f.stem.split('_'))
  if x<=l<r<=X and y<=t<b<=Y:break
 else:raise ValueError(s,l,t)
 a=np.array(Image.open(f).convert('L'))[t-y:b-y,l-x:r-x]
 print(s,l,t,r,b,c)
 for k in (35,45,55):
  z=(a<int(np.median(a))-k).sum(axis=0)>=3
  print(k,[(int(i+l),int(j+l),int(j-i)) for i,j in zip(np.flatnonzero(np.diff(np.r_[0,(~z).astype(int),0])==1),np.flatnonzero(np.diff(np.r_[0,(~z).astype(int),0])==-1)) if j-i>=5 and i+l<c+35 and j+l>c-35])

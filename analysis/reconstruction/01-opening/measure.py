from prepare import *
import numpy as np
strips={int(r['scan']):(int(r['x']),int(r['y'])) for r in rows('strips.csv')}
with open('intervals.csv','w') as f:
 w=writer(f,'scan panel center_x y0 y1 features median x0_25 x1_25 width_25 x0_40 x1_40 width_40')
 for line in open('targets.txt'):
  s,c,t,b,note=line.strip().split(' ',4);s=int(s);x,y=strips[s];c=x+int(c);t=y+int(t);b=y+int(b)
  a=np.asarray(Image.open(root/index[s]['file']).crop((c-75,t,c+76,b)).convert('L'))
  med=int(np.median(a));res=[]
  for k in (25,40):
   dark=a.astype(int)<=med-k
   hits=(dark[1:] & dark[:-1]).any(axis=0)
   left=np.flatnonzero(hits[:75]);right=np.flatnonzero(hits[76:])
   if hits[75] or len(left)==0 or len(right)==0:res+=['']*3;continue
   l=c-75+int(left[-1])+1;r=c+1+int(right[0])
   res.extend([l,r,r-l])
  w.writerow([s,panels[s],c,t,b,note,med,*res])

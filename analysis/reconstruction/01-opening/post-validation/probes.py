from inputs import *
import numpy as np
probes=[];details=read('details.csv')
for line in open('probes.txt'):
 j,x,y,v,label=line.strip().split(' ',4);x,y,v=map(int,(x,y,v))
 r=details[int(j)-1];s=int(r['scan']);assert s in S and int(r['x0'])<=x<int(r['x1']) and int(r['y0'])<=y<v<=int(r['y1'])
 a=np.array(Image.open(root/idx[s]['file']).crop((x-70,y,x+71,v)).convert('L'),dtype=int)
 med=int(np.median(a));res=[]
 for cutoff in (28,43):
  dark=a<=med-cutoff;hits=(dark[1:] & dark[:-1]).any(axis=0)
  l=np.flatnonzero(hits[:70]);h=np.flatnonzero(hits[71:])
  if hits[70] or not len(l) or not len(h):res+=['']*3;continue
  start=x-70+int(l[-1])+1;end=x+1+int(h[0]);res.extend([start,end,end-start])
 probes.append([s,r['panel'],r['crop'],x,y,v,label,med,*res])
write('measurements.csv','scan panel crop seed_x y0 y1 area median x0_28 x1_28 width_28 x0_43 x1_43 width_43',probes)

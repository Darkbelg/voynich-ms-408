from make import *
import numpy as np
windows={r['id']:r for f in Path('.').glob('r??/?.csv') for r in read(f)}
out=[]
for line in open('probes.txt'):
 id,x,t,b,features=line.strip().split(' ',4)
 x,t,b=map(int,(x,t,b));s=int(windows[id]['scan'])
 a=np.asarray(Image.open(root/index[s]['file']).crop((x-65,t,x+66,b)).convert('L'),dtype=int)
 med=int(np.median(a));res=[]
 for cutoff in (25,40):
  dark=a<=med-cutoff;hits=(dark[1:] & dark[:-1]).any(axis=0)
  l=np.flatnonzero(hits[:65]);r=np.flatnonzero(hits[66:])
  if hits[65] or not len(l) or not len(r):res+=['']*3;continue
  start=x-65+int(l[-1])+1;end=x+1+int(r[0]);res.extend([start,end,end-start])
 out.append([s,panel[s],id,x,t,b,features,med,*res])
write('measurements.csv','scan panel target seed_x y0 y1 features median x0_25 x1_25 width_25 x0_40 x1_40 width_40',out)

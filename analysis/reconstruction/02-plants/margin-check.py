from PIL import Image
import csv,numpy as np
for row in csv.DictReader(open('sources.csv')):
 if row['order']=='98':
  im=Image.open('../../../'+row['file'])
  for a,b,y,Y in [(760,1090,627,655),(760,1090,708,729),(760,1090,789,820),(760,1090,950,980),(730,1060,1975,2005),(700,1040,2270,2305),(700,1060,2600,2628)]:
   arr=np.asarray(im.crop((a,y,b,Y))).min(axis=2)
   print(a,b,y,Y)
   for t in (125,135,145):
    v=np.where((arr<t).sum(axis=0)>=2)[0]+a
    print(t,[(int(k.min()),int(k.max()+1)) for k in np.split(v,np.where(np.diff(v)>2)[0]+1) if len(k)>1])

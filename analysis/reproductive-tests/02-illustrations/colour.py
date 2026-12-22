from pairs import *
import numpy as np
samples=[
(141,(1490,1370,1520,1395),(2330,1520,2370,1570),'78r green field'),
(154,(2160,691,2190,716),(2620,1130,2660,1180),'84v blue field'),
(153,(1470,730,1530,764),(2400,593,2420,619),'84r background'),
(153,(1931,1865,1945,1883),(2270,1820,2290,1840),'84r small opening'),
(153,(1889,1905,1928,1933),(2270,1820,2290,1840),'84r small side'),
(m(12),(145,390,219,430),(310,388,343,424),'G.74 12r below basin'),
(v(13),(424,1094,568,1154),(985,1080,1100,1140),'BH 838 13r pool'),
(m(3),(135,342,229,358),(315,329,353,371),'G.74 3r pool'),
(v(4),(452,1001,626,1033),(980,1001,1060,1033),'BH 838 4r pool'),
('german/originals/parzival.jpg',(73,322,85,338),(21,195,74,249),'339 135r cheek A'),
('german/originals/lauber.jpg',(79,364,91,380),(27,237,80,291),'339 135r cheek B')]
with open('colour.csv','w') as f:
 w=csv.writer(f);w.writerow(['location','source','sample_xyxy','reference_xyxy','R','G','B','ref_R','ref_G','ref_B','G-B minus reference G-B'])
 for k,b,r,t in samples:
  p='../../../'+rows[k]['file'] if isinstance(k,int) else k
  im=Image.open(p)
  def med(box):return np.median(np.asarray(im.crop(box)).reshape(-1,3),axis=0)
  a=med(b);z=med(r);w.writerow([t,p,b,r,*a,*z,round(a[1]-a[2]-z[1]+z[2],1)])

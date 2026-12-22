from prepare import *
with open('details.csv','w') as f:
 w=writer(f,'scan panel file x0 y0 x1 y1')
 for s,box in [(3,(520,335,1060,690)),(4,(550,1740,1350,2150)),(5,(2020,1170,2530,1660)),(18,(1980,3300,2500,3690)),(24,(1480,1780,2420,2400)),(28,(680,280,1900,780)),(39,(450,520,1150,940)),(43,(1200,570,1940,1010)),(56,(1500,1000,2510,2050)),(58,(1420,800,2300,1600))]:
  p=f'details/{s:03}.png'
  Image.open(root/index[s]['file']).crop(box).save(p);w.writerow([s,panels[s],p,*box])
 for s,box in [(28,(1500,400,2510,1280)),(42,(1620,400,2560,1200)),(53,(1100,820,2150,1180)),(11,(350,430,2100,1200))]:
  p=f'details/check{s}.png'; Image.open(root/index[s]['file']).crop(box).save(p);w.writerow([s,panels[s],p,*box])
for s,box,k in [(28,(95,70,410,180),4),(56,(485,580,600,700),5),(5,(280,210,478,340),4)]:
 im=Image.open(f'details/{s:03}.png').crop(box);im.resize((im.width*k,im.height*k)).save(f'details/zoom{s}.png')

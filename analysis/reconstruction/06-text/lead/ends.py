from sources import *
cases={183:(1340,215,2440,654),191:(1540,2830,2470,3380),197:(1300,2700,2360,3290),199:(840,1280,2350,1900),203:(1100,1230,2420,1890)}
for s,box in cases.items():
 Image.open(original(s)).crop(box).save(f'lead/end{s}.png')

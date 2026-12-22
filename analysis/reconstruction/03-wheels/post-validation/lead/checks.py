from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
checks={109:[(280,980,1340,1380),(1100,370,2080,909),(444,1340,1720,1640)],110:[(500,1790,1470,2410),(2130,1800,2900,2320)],111:[(1120,830,2250,1560),(282,1350,1470,1785)],112:[(2150,240,2900,1020),(2010,1740,2880,2220),(1420,1950,2090,2550)]}
rows=[]
for r in read('sources.csv'):
    s=int(r['order'])
    with Image.open(r['local']) as im:
        for i,b in enumerate(checks[s]):
            f=f'lead/{s}check{i}.png'
            im.crop(b).save(f)
            rows.append([s,*b,f])
write('lead/checks.csv','scan x0 y0 x1 y1 crop',rows)

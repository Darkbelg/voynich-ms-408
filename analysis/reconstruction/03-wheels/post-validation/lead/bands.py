from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
data=[]
for r in read('sources.csv'):
    s=int(r['order'])
    if s not in (111,112):continue
    bands=[(300,300,2040,660),(300,625,2040,1140),(300,1110,1580,1560),(300,1520,1580,2110)] if s==111 else [(800,360,2320,970),(760,2000,2040,2530),(760,2490,2040,3000)]
    with Image.open(r['local']) as im:
        for i,b in enumerate(bands,1):
            path=f'lead/{s}row{i}.png'
            im.crop(b).save(path)
            data.append([s,*b,path])
write('lead/bands.csv','scan x0 y0 x1 y1 crop',data)

from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
boxes={114:(2300,880,2990,2080),121:(4150,830,4970,2030),125:(1710,1150,2490,2350),127:(2710,1150,3510,2350),130:(3480,810,4310,2010),134:(2050,1070,2850,2270)}
for s,box in boxes.items():
    with Image.open(root/index[s]['file']) as im:
        im.crop(box).save(here/f'lead/{s}.png')
    with Image.open(here/f'lead/{s}.png') as im:
        im.transpose(Image.Transpose.ROTATE_90).save(here/f'lead/{s}-side.png')
header='scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split()
with (here/'lead/spans.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(header)
    for row in (here/'lead/observations.txt').read_text().splitlines():
        if '|' not in row:
            s,p,l=row.split()
            x,y,r,b=boxes[int(s)]
            i=0
            continue
        i+=1
        a,c,d,e,t=row.split(' ',4)
        obs,alt,gap=(t.split(' | ')+[''])[:3]
        w.writerow([s,p,'lead',l,i,r-int(e),y+int(a),r-int(c),y+int(d),obs,alt,gap,'partial-arc'])

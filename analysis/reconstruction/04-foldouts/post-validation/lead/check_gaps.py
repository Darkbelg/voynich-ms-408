"""Independent local checks. Run from post-validation/. No adjustment of reader gaps."""
from pathlib import Path
from PIL import Image
import numpy as np,csv
checks=[(139,235,2810,380,2846,292),(139,167,1634,303,1659,197),(140,626,1695,723,1726,651),(140,2538,1363,2699,1407,2676),(147,1930,248,2190,344,2099),(147,1480,2566,1825,2601,1750),(148,788,2676,1085,2716,951),(148,2310,492,2600,534,2545)]
paths={int(r['order']):Path('../../../..')/r['file'] for r in csv.DictReader(open('sources/index.csv'))}
with open('lead/check_gaps.csv','w') as f:
 w=csv.writer(f);w.writerow('scan x0 y0 x1 y1 probe_x threshold start_x end_x gap_px'.split())
 for s,x,y,u,v,p in checks:
  with Image.open(paths[s]) as im:a=np.asarray(im.crop((x,y,u,v)).convert('L'))
  for cutoff in [125,140,155]:
   dark=np.flatnonzero((a<cutoff).sum(0)>=2)+x
   l=dark[dark<p];r=dark[dark>=p]
   if not len(l) or not len(r):print('no endpoint',s,p,cutoff);continue
   start=l[-1]+1;end=r[0];print(s,p,cutoff,start,end,end-start)
   w.writerow((s,x,y,u,v,p,cutoff,start,end,end-start))

from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from PIL import Image
T=D/'bends'
with open(T/'rows.csv','w')as f:
 w=csv.writer(f);w.writerow('scan folio x0 y0 x1 y1 crop local yale sha256'.split())
 for n in (184,185,189,190,192,201):
  p=pages[n-1]
  ys=[int(r['y']) for r in read(T/'key.csv',',') if int(r['scan'])==n]
  b=(0,min(ys)-162,p['w'],max(ys)+122)
  with Image.open(D/p['file'])as im:im.crop(b).save(T/f'{n}.png')
  w.writerow([n,p['label'],*b,f'{n}.png','../'+p['file'],p['url'],p['sha']])

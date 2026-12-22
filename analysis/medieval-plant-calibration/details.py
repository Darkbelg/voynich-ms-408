from PIL import Image
from pathlib import Path
import csv
rows=csv.DictReader(open('../../index.csv'))
for r in rows:
 k=r['yale_label']
 if k in ['1v','29r','41v']:
  box={'1v':(1280,380,1760,780),'29r':(1240,635,1700,1600),'41v':(1160,310,2280,830)}[k]
  Image.open(Path('../..')/r['file']).crop(box).save('f'+k+'.png')

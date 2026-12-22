from pathlib import Path
from PIL import Image
import sys,csv
base=Path(__file__).resolve().parent
reader,n,*coords=sys.argv[1:]
if reader!='lead':
 pair=next(r for r in csv.DictReader(open(base/'sources/pairs.csv')) if r['reader']==reader)
 assert n in (pair['first'],pair['second'])
r=next(r for r in csv.DictReader(open(base/'sources/index.csv')) if r['order']==n)
with Image.open(base.parents[3]/r['file']) as im:
 box=tuple(map(int,coords)) if coords else (0,0,*im.size)
 assert 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height
 pic=im.crop(box).convert('RGB')
 if not coords:pic.thumbnail((970,1300))
 path=(base/'lead' if reader=='lead' else base/'readers'/reader)/(n+'_'+('_'.join(coords) or 'context')+'.png')
 pic.save(path);print(path,box,pic.size)

from pathlib import Path
from PIL import Image,ImageDraw
import csv,hashlib
nav={r['scan']:r for r in csv.DictReader(open('sources/post-validation-navigation.csv'))}
with open('sources/links.md','w') as f:
 print('# Yale University Library · Beinecke MS 408\n\n[Catalogue](https://collections.library.yale.edu/catalog/2002046) · [Local filtered index](index.csv) · [Geometry](post-validation-navigation.csv) · [Assignments](pairs.csv). All accessed locally 2026-12-17. Download dates and TIFF version labels unconfirmed. Paths in the index are project-relative.\n',file=f)
 for r in csv.DictReader(open('sources/index.csv')):
  n=r['order'];assert n in ['139','140','147','148']
  path=Path('../../../..')/r['file']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
  print(f"- {n} · [{nav[n]['panel']}](../{path}) · [Yale original]({r['yale_original_url']}) · {r['sha256']}",file=f)
  with Image.open(path) as im:
   w,h=im.size;assert (w,h)==(int(nav[n]['right']),int(nav[n]['bottom']))
   base=Image.new('RGB',(w//3+50,h//3+35),'white');base.paste(im.convert('RGB').resize((w//3,h//3)),(45,30))
   draw=ImageDraw.Draw(base)
   for y in range(0,h,150):draw.text((3,26+y//3),str(y),'black')
   for x in range(0,w,300):draw.text((43+x//3,8),str(x),'black')
   base.save('lead/'+n+'.png')

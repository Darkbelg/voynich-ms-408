from pathlib import Path
from PIL import Image,ImageDraw
import random,csv,hashlib
base=Path('../reproductive-tests/01-plants')
sources={r['id']:r for r in csv.DictReader(open(base/'sources.csv'))}
def source(k):
 r=sources[k]
 p=base/r['path']
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
 return Image.open(p).convert('RGB')
for d in ['cards','labels']:Path(d).mkdir(exist_ok=True)
lines=Path('boxes.txt').read_text().splitlines()
random.Random(408).shuffle(lines)
lookup=list(range(101,101+len(lines)))
random.Random(932).shuffle(lookup)
with open('key.csv','w') as f:
 w=csv.writer(f);w.writerow(['card','strip','subject','id','crop_pixels','masks_pixels'])
 for j,line in enumerate(lines):
  id,*coords=line.split(); k=id.rstrip('abc'); im=source(k)
  a,b=(530,706) if k.startswith('E') else (400,540)
  boxes=[tuple(round(int(v)*s) for v,s in zip(c.split(','),[im.width/a,im.height/b]*2)) for c in coords]
  x,y,r,t=boxes[0]
  # Strips include margin beside and beyond each mask. Include uncropped marginal writing too.
  lab=im.copy(); ImageDraw.Draw(lab).rectangle((x,y,r-1,t-1),'#d0d0d0')
  for l,u,h,v in boxes[1:]:
   lab.paste(im.crop((l,u,h,v)),(l,u))
   ImageDraw.Draw(im).rectangle((l,u,h-1,v-1),'#e1dacf')
  lab.thumbnail((1000,1400));lab.save(f'labels/L{lookup[j]}.jpg',quality=92)
  card=im.crop(boxes[0]);card.thumbnail((680,850));code=f'P{j+1:02}'
  card.save(f'cards/{code}.png')
  w.writerow([code,'L'+str(lookup[j]),id,k,*[' '.join(','.join(map(str,c)) for c in group) for group in [boxes[:1],boxes[1:]]]])
def sheet():
 for j in [0,21]:
  out=Image.new('RGB',(1470,1050),'white')
  for i,p in enumerate(sorted(Path('cards').glob('*.png'))[j:j+21]):
   im=Image.open(p);im.thumbnail((210,330));x=i%7*210;y=i//7*350;out.paste(im,(x,y+20));ImageDraw.Draw(out).text((x,y),p.stem,fill='black')
  out.save(f'check{j}.jpg',quality=95)
sheet()

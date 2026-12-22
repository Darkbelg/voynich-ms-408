from pathlib import Path
from PIL import Image, ImageDraw
here=Path(__file__).parent.resolve()
items='jac-0005 jac-0006 m873-016-02 m873-016-03 jac-0058 clm28531-w3-086 m873-132-02 jac-0108 jac-0013 jac-0014 auslasser-193r auslasser-097r m873-080-01 jac-0057 m652-0006 H133'.split()
for j in range(2):
 out=Image.new('RGB',(1760,1140),'white')
 d=ImageDraw.Draw(out)
 for i,k in enumerate(items[8*j:8*j+8]):
  f=here/('../../herbal-index/views/'+k+'.jpg')
  im=Image.open(f)
  im.thumbnail((434,535))
  x=i%4*440
  y=i//4*570
  out.paste(im,(x,y+20))
  d.text((x+10,y+5),k,fill='black')
 out.save(here/f'compare{j}.jpg',quality=93)
import csv,hashlib
root=here.parents[2]
def records(t):
 with open(root/'analysis/herbal-index'/t) as f:
  return {r['id']:r for r in csv.DictReader(f,delimiter='\t')}
plants=records('plants.tsv')
sources=records('sources.tsv')
items=items[:-1]+['marciana-0463','auslasser-232r','jac-0216']
def verified(f,h):
 p=root/f.split('#')[0]
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,f
with open(here/'sources.md','w') as f:
 print('# Local sources and originals\n\nOrdinary Yale University Library, Beinecke MS 408. Retrieval dates unknown. Existing scans documented in the [index](../../../index.csv). SHA-256 checked against the local files.\n', file=f)
 for r in csv.reader(open(root/'index.csv')):
  if r[0] in ('21','79','80','112','173'):
   verified(r[3],r[7])
   print(f'* Scan {r[0]}, [f{r[1]}](../../../{r[3]}) · [Yale {r[2]}]({r[8]}) · {r[7]}',file=f)
 print('\nHistorical comparison pictures in [plants](../../herbal-index/plants.tsv), metadata from [the register](../../herbal-index/sources.tsv). The item codes key the contact sheets. The catalogue names are leads. SHA-256 for each original.\n',file=f)
 for k in items:
  a=plants[k]
  b=sources[k]
  verified(b['original'],b['sha256'])
  print(f"* [{k}](../../herbal-index/views/{k}.jpg) · {a['title']}, {a['location']}, {a['box'] or 'whole catalogued view'} · {b['institution_or_author']}, {b['retrieved']}, {b['version_or_location']} · [local](../../../{b['original']}) · [original]({b['url']}) · {b['sha256']}",file=f)
out=Image.new('RGB',(1400,600),'white')
for i,k in enumerate(items[-3:]):
 im=Image.open(here/('../../herbal-index/views/'+k+'.jpg'))
 im.thumbnail((455,570))
 out.paste(im,(i*465,20))
 ImageDraw.Draw(out).text((i*465,4),k,fill='black')
out.save(here/'compare2.jpg',quality=93)

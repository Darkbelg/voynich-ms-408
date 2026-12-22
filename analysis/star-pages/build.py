from pathlib import Path
import csv,json,hashlib
from PIL import Image,ImageDraw
root=Path('../..')
index={int(r['order']):r for r in csv.DictReader(open(root/'index.csv'))}
regions={r['panel']:list(map(int,[r['left'],r['top'],r['right'],r['bottom']])) for r in csv.DictReader(open(root/'inventory/panels.csv'))}
regions["101r-L"][2]=regions["101r-R"][2]
items=[]
def fitted(a,w,h):a.thumbnail((w,h));return a
def around(a,x,y,w,h):
 l=min(max(0,x-w//2),a.width-w);t=min(max(0,y-h//2),a.height-h)
 return (l,t,l+w,t+h)
def plates():
 Path('plates').mkdir(exist_ok=True)
 Path('tmp').mkdir(exist_ok=True)
 sheets=[Image.new('RGB',(1400,1020),'#222') for i in range(3)]
 prev=None
 for j,line in enumerate(Path('entries.txt').read_text().splitlines()):
  scan,folio,group,xy,title,detail,opinion=line.split('|')
  i=int(scan);r=index[i];x,y,w=map(int,xy.split())
  if i!=prev:
   a=Image.open(root/r['file']).convert('RGB');prev=i
  panel=regions[folio] if i!=158 else [0,0,a.width,a.height]
  box=around(a,x,y,w,round(w*.65))
  boxes=[box]
  if i==115:
   boxes=[around(a,u,v,310,360) for u,v in [(719,230),(490,1303),(484,1875)]]
   crop=Image.new('RGB',(942,360),'#f1e2c7')
   for k,b in enumerate(boxes):crop.paste(a.crop(b),(316*k,0))
  else:crop=a.crop(box)
  tag=f'{j+1:02d}'
  page=fitted(a.crop(panel),1100,1340)
  small=page.copy()
  for name,pic in [('page',page),('detail',fitted(crop,950,660))]:
   pic.save(f'plates/{tag}-{name}.jpg',quality=90)
   fitted(pic,392 if name=='page' else 490,498 if name=='page' else 315).save(f'tmp/{tag}-{name}.jpg',quality=81)
  sh=sheets[j//25];ox=(j%5)*280;oy=(j%25//5)*204
  sh.paste(fitted(crop,278,181),(ox,oy+20));ImageDraw.Draw(sh).text((ox+4,oy+1),f'{tag}   {folio}',font_size=14)
  items.append(dict(key=tag,scan=i,folio=folio,group=group,title=title,detail=detail,opinion=opinion,source=r['yale_original_url'],local='../../'+r['file'],panel=panel,boxes=boxes))
 for k,sh in enumerate(sheets):sh.save(f'tmp/check{k}.jpg',quality=90)
 Path('pages.json').write_text(json.dumps(items,ensure_ascii=False,indent=1))
 with open('sources.csv','w') as f:
  w=csv.writer(f);w.writerow(['scan','folio','local_path','original','source','image_id','retrieval','reviewed','sha256','review_numbers'])
  for i,r in index.items():
   w.writerow([i,r['yale_label'],'../../'+r['file'],r['yale_original_url'],'Yale University Library, Beinecke MS 408',r['image_id'],'unknown, existing TIFF','2026-12-17',r['sha256'],' '.join(a['key'] for a in items if a['scan']==i)])
def publish():
 items=json.loads(Path('pages.json').read_text())
 for preview in (True,False):
  base=(str(Path('tmp').resolve())+'/') if preview else 'plates/'
  images=''.join(f'<div class="pair" hidden><div class="left"><div class="framed"><img class="page" alt="Folio {r["folio"]}" src="{base}{r["key"]}-page.jpg"></div></div><img class="close" alt="Detail of {r["folio"]}" src="{base}{r["key"]}-detail.jpg"></div>' for r in items)
  html=Path('template.html').read_text().replace('PACKED_IMAGES',images).replace('PACKED_DATA',json.dumps(items,ensure_ascii=False)).replace('INLINE_MODE',str(preview).lower())
  Path('tmp/inline.html' if preview else 'index.html').write_text(html)
if __name__=='__main__':
 plates()
 if Path('template.html').exists():publish()

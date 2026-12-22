from pathlib import Path
import hashlib,csv
from PIL import Image,ImageDraw
from datetime import datetime
root=Path('../../..')
allow={int(r['scan']) for r in csv.DictReader(open('../10-checks/split.csv')) if 135<=int(r['scan'])<=158 and r['split']=='development'}
idx={int(r['order']):r for r in csv.DictReader(open(root/'index.csv')) if int(r['order']) in allow}
assert allow=={int(r['scan']) for r in csv.DictReader(open('sources/panels.csv'))}
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''): h.update(b)
 return h.hexdigest()
with open('sources/navigation.sha256','w') as f:
 for p in (root/'index.csv',root/'inventory/panels.csv',*[Path('../10-checks')/name for name in ('READY.md','split.csv','protocol.md')]):print(sha(p),'',p,file=f)
with open('sources/index.csv','w') as f,open('sources/links.md','w') as g:
 w=csv.writer(f);w.writerow([*idx[135],'local_birth_date','institution'])
 print('# Yale University Library · Beinecke MS 408\n\n[Catalogue](https://collections.library.yale.edu/catalog/2002046) · [Local image index](../../../../index.csv) · [Filtered index and verified SHA-256 values](index.csv) · [Panel navigation](panels.csv). Accessed locally 2026-12-17. File creation dates are local provenance only. Original download dates and image versions are unconfirmed.\n',file=g)
 sheet=Image.new('RGB',(1400,4*465),'white')
 for j,(n,r) in enumerate(idx.items()):
  p=root/r['file'];assert sha(p)==r['sha256']
  w.writerow([*r.values(),datetime.fromtimestamp(p.stat().st_birthtime).date(),'Yale University Library'])
  print(f"- {n} · [{r['yale_label']}](../{p}) · [Yale TIFF]({r['yale_original_url']})",file=g)
  with Image.open(p) as im:
   assert im.size==(int(r['width']),int(r['height']))
   im.thumbnail((345,438) if n<155 else (1380,900))
   if n<155:
    x,y=j%4*350,j//4*465;sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x+3,y+439),str(n),'black')
   else:im.save(f'lead/{n}.png')
 sheet.save('lead/survey.png')

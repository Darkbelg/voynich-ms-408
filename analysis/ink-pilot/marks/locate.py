import csv,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
rows=list(csv.DictReader(open('../pilot.csv')))
pages=Image.new('RGB',(1400,4*325),'white')
sources=['# Yale University Library, Beinecke MS 408','', 'From the [pilot register](../pilot.csv). Date is the local file date, 2026-12-17, with no separate retrieval log. No version supplied. PNG and JPEG checksums are in that register. TIFF and derivative hashes and RGB crop identity checked locally. Boxes in original pixels, exclusive right and bottom.','', '|ID|Folio|TIFF|Reference|Detail|Panel|Study box|SHA-256 of TIFF|','|---|---|---|---|---|---|---|---|']
for i,r in enumerate(rows):
 p=r['id']
 def file(k):return Path('..')/r[k]
 for k,h in [('source','sha256'),('context','context_sha256'),('overview','overview_sha256')]:
  assert hashlib.sha256(file(k).read_bytes()).hexdigest()==r[h]
 im=Image.open(file('context'))
 x,y,a,b=[int(r['crop_'+k]) for k in ('x0','y0','x1','y1')]
 assert Image.open(file('source')).crop((x,y,a,b)).convert('RGB').tobytes()==im.tobytes()
 box=','.join(r[k] for k in ('x0','y0','x1','y1'))
 sources.append(f"|{p}|{r['folio_or_panel']}|[local]({file('source')})|[Yale {r['yale_id']}]({r['url']})|[PNG]({file('context')})|[JPG]({file('overview')})|{box}|{r['sha256']}|")
 thumb=Image.open(file('overview'))
 thumb.thumbnail((275,300))
 pages.paste(thumb,(i//4*280,i%4*325))
 ImageDraw.Draw(pages).text((i//4*280,i%4*325+301),p,fill='black')
pages.save('orientation.jpg',quality=92)
Path('sources.md').write_text('\n'.join(sources)+'\n')
print('20 matched')

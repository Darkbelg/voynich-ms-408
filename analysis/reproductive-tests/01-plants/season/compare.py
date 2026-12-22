"""Reproduce the reduced comparison, from the project archive."""
from pathlib import Path
from PIL import Image,ImageDraw
import csv
here=Path(__file__).resolve().parent
root=here.parents[3]
rows=list(csv.DictReader((root/'Historical plant matches.csv').open(encoding='utf-8-sig')))
gallery=Image.new("RGB",(1500,1240),'white')
for j,(line,plate) in enumerate([(386,None),(464,None),(500,None),(None,123),(None,124),(722,None),(None,154),(758,None),(432,None),(630,None)]):
 if line:
  r=rows[line-2]
  with Image.open(root/r['Source TIFF']) as page:
   im=page.crop(tuple(int(r[c]) for c in ('Crop left','Top','Right','Bottom')))
  label=r['Folio']+' '+r['Position']
 else:
  im=Image.open(next((root/'analysis/historical/plates').glob(str(plate)+'_*.jpg')))
  label='Auslasser '+str(plate)+'r'
 im.thumbnail((296,580),Image.Resampling.LANCZOS)
 x=300*(j%5); y=620*(j//5)
 gallery.paste(im,(x+(300-im.width)//2,y+26+(580-im.height)//2))
 ImageDraw.Draw(gallery).text((x+15,y+4),label,fill='black',font_size=17)
gallery.save(here/'compare.jpg',quality=94)

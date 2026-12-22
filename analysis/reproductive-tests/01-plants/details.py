from PIL import Image,ImageDraw
from pathlib import Path
import csv
rows={int(r['row']):r for r in csv.DictReader(open('drawings.csv'))}
def panel(name,ids,cols):
 s=Image.new('RGB',(cols*410,550*((len(ids)+cols-1)//cols)),'white')
 d=ImageDraw.Draw(s)
 for j,i in enumerate(ids):
  if isinstance(i,int):
   r=rows[i]
   im=Image.open(r['scan']).crop(tuple(map(int,r['xyxy'].split())))
   cap=r['folio']+' '+r['position']+'    '+str(i)
  else:
   im=Image.open('originals/'+i+'.jpg')
   cap='Auslasser '+i if i.isnumeric() else i
  im.thumbnail((405,520))
  x=j%cols*410;y=j//cols*550
  s.paste(im,(x+(410-im.width)//2,y+22))
  d.text((x+15,y+3),cap,fill='black')
 s.save(name+'.jpg',quality=92)
panel('bath',[117,'275','291',279,700,540,853,865,188,'258',758,794],4)
panel('controls',[52,157,'197','201',127,'210',404,'173',337,531,752,'240'],4)
for i,b in [(291,(0,0,1310,740)),(258,(0,0,800,760)),(240,(0,2100,800,3040)),(275,(0,1960,1630,2680))]:
 Image.open('originals/%s.jpg'%i).crop(b).save('views/label%s.jpg'%i,quality=95)
im=Image.open(rows[700]['scan']).crop((1530,1020,4080,3650))
im.thumbnail((900,940));im.save('views/opening.jpg',quality=92)

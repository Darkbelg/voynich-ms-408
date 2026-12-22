from PIL import Image,ImageDraw
import csv,hashlib
from pathlib import Path
register=list(csv.DictReader(open('../pilot.csv')))
if __name__=='__main__':
 with open('sources.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=register[0].keys());w.writeheader()
  for r in register:
   d=r['id']
   for key,hashkey in [('context','context_sha256'),('overview','overview_sha256'),('source','sha256')]:
    r[key]='../'+r[key]
    assert hashlib.sha256(Path(r[key]).read_bytes()).hexdigest()==r[hashkey]
   w.writerow(r)
   im=Image.open(r['context']).convert('RGB')
   a=im.resize((im.width//2,im.height//2))
   g=ImageDraw.Draw(a)
   g.rectangle((107,90,a.width-107,a.height-90),outline='red')
   for x in range(0,a.width,50):
    for y in range(0,a.height,50):
     g.point((x,y),fill='red')
     if not x or not y:g.text((x,y),str(x or y),fill='blue')
   g.text((25,20),d,fill='red')
   a.save('maps/'+d+'.jpg',quality=90)

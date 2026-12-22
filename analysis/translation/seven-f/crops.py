from pathlib import Path
import csv,hashlib
from PIL import Image
D=Path(__file__).resolve().parent
R=D.parents[2]
S={int(s['order']):s for s in csv.DictReader((R/'index.csv').open())}
views=[(161,'herb',(240,0,2110,1100),1,0),(130,'wheel',(6190,970,7390,2080),1,0),(130,'group',(6610,1450,6760,1710),4,90)]
views.extend([(161,'left',(570,290,910,480),4,0),(161,'pair',(876,348,1318,512),4,0),(161,'right',(1290,345,1900,535),2,0),(161,'below',(500,810,1900,1030),1,0),(130,'pairwheel',(6440,1240,6890,1880),2,90),(161,'fullrow',(0,100,2714,960),1,0)])
views.extend([(161,'end',(1720,165,2370,620),2,0),(130,'ring',(5900,400,8100,2600),0.5,0)])
if __name__=='__main__':
 for n,name,box,m,turn in views:
  path=R/S[n]['file']
  assert hashlib.sha256(path.read_bytes()).hexdigest()==S[n]['sha256']
  with Image.open(path) as src:
   im=src.crop(box).rotate(-turn,expand=True)
   im.resize((int(im.width*m),int(im.height*m)),Image.Resampling.NEAREST if m>=1 else Image.Resampling.BICUBIC).save(D/(name+'.png'))

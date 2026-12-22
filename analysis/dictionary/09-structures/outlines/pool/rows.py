from pathlib import Path
from PIL import Image
T=Path(__file__).resolve().parent
for n,b in [(134,(1050,280,2310,915)),(153,(0,270,2490,860)),(153,(200,830,2440,1190))]:
 with Image.open(next((T.parents[4]/'images').glob(str(n)+'_*.tif')))as im:
  im.crop(b).save(T/f'{n}-{b[1]}.png')
with Image.open(T.parents[4]/'images/134_73v_1006207.tif')as im:
 im.crop((1940,688,2320,1008)).resize((760,640)).save(T/'134-rim.png')

from PIL import Image,ImageDraw
from pathlib import Path
for k in range(3):
 out=Image.new('RGB',(8*205,1480),'#333333')
 for j in range(8):
  i=183+8*k+j
  a=Image.open(next(Path('../../images').glob('%03d_*'%i))); x=0 if i%2 else 215
  a=a.crop((x,0,x+510,3520));a.thumbnail((204,1430));out.paste(a,(j*205,25));ImageDraw.Draw(out).text((j*205,2),str(i),font_size=19)
 out.save('tmp/m%d.jpg'%k,quality=92)

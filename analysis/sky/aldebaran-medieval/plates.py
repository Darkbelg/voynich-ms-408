from PIL import Image,ImageDraw
from pathlib import Path
import glob
def original(i):
    return Image.open(glob.glob('../../../images/%03d_*'%i)[0]).convert('RGB')
def save(im,name,width):
    im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS).save('figures/'+name+'.jpg',quality=95)
r=original(123)
save(r,'sheet',2000)
save(r.crop((4300,550,6800,3000)),'panel',1600)
save(r.crop((4400,925,5680,1645)),'detail',1536)
for i in [121,122,124,125]:
    save(original(i),str(i),1350 if i!=125 else 650)
save(r.crop((4620,480,7240,3100)),'wheel',1310)
save(original(124).crop((3510,640,5500,2710)),'reverse',995)

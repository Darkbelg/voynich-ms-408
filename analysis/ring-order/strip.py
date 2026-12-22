from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
im=np.asarray(Image.open('../../images/114_57v_1006187.tif').convert('RGB'))
s=np.arange(6000)
t=s*2*np.pi/6000
r=np.arange(1150,709,-1)[:,None]
x=np.rint(1728+r*np.sin(t)).astype(int)
y=np.rint(1461-r*np.cos(t)).astype(int)
strip=Image.fromarray(im[y,x])
strip.save('strip.png')
out=Image.new('RGB',(1500,4*300),'white')
for i in range(4):
 out.paste(strip.crop((i*1500,70,i*1500+1500,330)),(0,300*i+30))
d=ImageDraw.Draw(out)
for j in range(0,6000,50):
 i,k=divmod(j,1500)
 d.text((k,i*300+7),str(j),'black')
 d.line((k,300*i+20,k,300*i+33),'black')
out.save('chart.png')

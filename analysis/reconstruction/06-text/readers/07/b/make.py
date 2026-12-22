from PIL import Image,ImageDraw
import glob
for n in range(197,201):
 i=Image.open(glob.glob('../../../../../../images/%s_*.tif'%n)[0])
 for k,box in [('m',(100,1400,2550,1750)),('l',(100,2850,2550,3350)),('s',(100,600,400,i.height)),('t',(2250,600,2550,i.height)),('f',(400,3350,2250,i.height))]:
  d=i.crop(box);d.save(str(n)+k+'.png')
  if k in 'ml':
   a=ImageDraw.Draw(d)
   for x in range(0,d.width,100):
    for y in range(0,d.height,100):a.text((x,y),str(x+100),fill='blue')
   d.save(str(n)+k+'g.png')
  else:
   if k!='f':d=d.transpose(Image.Transpose.ROTATE_90)
   d.resize((d.width//2,d.height//2)).save(str(n)+k+'v.png')

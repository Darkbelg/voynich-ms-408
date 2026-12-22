from PIL import Image,ImageDraw
import glob
for n in range(197,201):
 i=Image.open(glob.glob('../../../../../images/%s_*.tif'%n)[0])
 i.resize((325,465)).save(str(n)+'c.png')
 d=i.crop((0,0,i.width,650));d.save(str(n)+'raw.png')
 a=ImageDraw.Draw(d)
 for x in range(0,i.width,100):
  for y in range(100,650,100):a.text((x,y),str(x),fill='blue')
 d.save(str(n)+'d.png')

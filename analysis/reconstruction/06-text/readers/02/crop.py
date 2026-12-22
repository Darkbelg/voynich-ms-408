from PIL import Image,ImageDraw
import glob,sys
n=sys.argv[1]
im=Image.open(glob.glob('../../../../../images/'+n+'_*.tif')[0])
if len(sys.argv)==2:
 im.thumbnail((430,600));im.save(n+'c.png')
else:
 h=int(sys.argv[2]); a=im.crop((0,0,im.width,h));a.save(n+'d.png')
 for i,x in enumerate([0,1400]):
  b=a.crop((x,0,min(x+1450,im.width),h));d=ImageDraw.Draw(b)
  for j in range(0,b.width,100):
   for y in range(0,h,100): d.text((j,y),str(j+x) if j else str(y),'blue')
  b.save(n+str(i)+'.png')

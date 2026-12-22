from PIL import Image,ImageDraw
import glob,sys
n=sys.argv[1]
im=Image.open(glob.glob('../../../../../images/'+n+'_*.tif')[0])
if len(sys.argv)==2:
 a=im.resize(tuple(x//8 for x in im.size))
 d=ImageDraw.Draw(a)
 for x in range(0,a.width,50):
  for y in range(0,a.height,50):d.text((x,y),f'{x*8},{y*8}',fill='red')
 a.save(n+'.jpg',quality=90)
for s in sys.argv[2:]:
 k,x,y,w,h=s.split(',')
 x,y,w,h=map(int,(x,y,w,h))
 a=im.crop((x,y,x+w,y+h))
 d=ImageDraw.Draw(a)
 for i in range(0,w,100):
  for j in range(0,h,100):d.text((i,j),f'{i+x},{j+y}',fill='red')
 a.save(k+'.jpg',quality=95)
 open('boxes','a').write(f'{n} {k} {x} {y} {x+w} {y+h}\n')

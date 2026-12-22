from PIL import Image
import sys,glob
n=sys.argv[1]
im=Image.open(glob.glob('../../../../../images/'+n+'_*.tif')[0])
if len(sys.argv)==2:
 im.thumbnail((1000,620));im.save(n+'.jpg',quality=90)
for a in sys.argv[2:]:
 k,x,y,w,h=a.split(',')
 x,y,w,h=map(int,(x,y,w,h))
 im.crop((x,y,x+w,y+h)).save(n+k+'.jpg',quality=96)
 with open('boxesC','a') as f:print('s1C'+n+k,x,y,x+w,y+h,file=f)

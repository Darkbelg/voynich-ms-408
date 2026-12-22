from PIL import Image,ImageDraw
import glob,sys
n=sys.argv[1]
i=Image.open(glob.glob('../../../../../../images/'+n+'_*.tif')[0])
w,h=i.size
x,r=(120,2530) if int(n)%2 else (280,2540)
j=i.crop((x,160,r,650));j.save(n+'.png')
d=ImageDraw.Draw(j)
for l in range(600,2500,100): d.text((l-x,4),str(l),fill='red')
for l in range(40,490,50): d.text((300,l),str(l+160),fill='red')
j.save(n+'g.png')

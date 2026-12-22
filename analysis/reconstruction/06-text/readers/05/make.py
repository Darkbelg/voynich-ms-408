from PIL import Image,ImageDraw
import glob,sys
n=sys.argv[1]
i=Image.open(glob.glob('../../../../../images/'+n+'_*.tif')[0])
i.resize((380,round(i.height*380/i.width))).save(n+'c.png')
for k,x,r in [('a',0,1400),('b',1300,i.width)]:
 j=i.crop((x,0,r,520));j.save(n+k+'.png')
 d=ImageDraw.Draw(j)
 for l in range(0,r-x,100): d.text((l,480),str(l+x),fill='red')
 for l in range(0,520,50): d.text((0,l),str(l),fill='red')
 j.save(n+k+'g.png')

from PIL import Image,ImageDraw
import glob,sys
n=sys.argv[1]
i=Image.open(glob.glob('../../../../../../images/'+n+'_*.tif')[0])
w,h=i.size
x,r=(120,2530) if int(n)%2 else (280,2540)
for k,y,z in [('m',1400,1750),('l',int(sys.argv[2]),int(sys.argv[2])+390)]:
 j=i.crop((x,y,r,z));j.save(n+k+'.png')
 d=ImageDraw.Draw(j)
 for l in range(600,2500,100): d.text((l-x,4),str(l),fill='red')
 for l in range(0,z-y,50): d.text((300,l),str(l+y),fill='red')
 j.save(n+k+'g.png')
j=Image.new('RGB',(800,h-520))
for a,b,c in [(x,x+420,0),(r-380,r,420)]:j.paste(i.crop((a,520,b,h)),(c,0))
j.save(n+'s.png');j.resize((320,(h-520)*2//5)).save(n+'p.png')
i.crop((x,int(sys.argv[2])+390,r,h)).save(n+'f.png')

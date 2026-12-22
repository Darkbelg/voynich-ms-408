from PIL import Image,ImageDraw
import glob,sys
n=sys.argv[1]
a=Image.open(glob.glob('../../../../../../images/'+n+'_*.tif')[0]);w,h=a.size
l,r,t,u,e={'186':(280,2590,2850,3100,466),'185':(130,2560,2820,3180,380),'184':(370,2600,2800,3200,630),'183':(130,2470,2980,3290,360)}[n]
v=Image.new('RGB',(e-l+260,h));v.paste(a.crop((l,0,e,h)));v.paste(a.crop((r-260,0,r,h)),(e-l,0));v.save(n+'m.png')
v.thumbnail((300,1600));v.save(n+'s.png')
for i,(y,z) in enumerate([(1370,1750),(t,u)]):
 b=a.crop((l,y,r,z));b.save(n+str(i)+'d.png');d=ImageDraw.Draw(b)
 for x in range(400,r,100):
  for j in range((y+99)//100*100,z,100):d.text((x-l,j-y),str(x) if x!=700 else str(j),'blue')
 b.save(n+str(i)+'.png')
a.crop((l,u,r,h)).save(n+'f.png')
with open('notes.md','a') as f:print(f'\n## {n}\n\nContext ../{n}c.png full (0,0,{w},{h}). Native PNG prefix {n}, x [{l},{r}) throughout. 0d y1370:1750, 1d y{t}:{u}, f y{u}:{h}. m joins left x{l}:{e} and right x{r-260}:{r} y0:{h}, surveyed reduced in s. 0 and 1 add positioning labels. Main block outside listed rows unrecorded, including intervening y500:1370 and y1750:{t}. Margins may include outer ends of main rows.\n',file=f)

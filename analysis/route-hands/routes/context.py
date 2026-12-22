from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv
rows=list(csv.DictReader(open('key.csv')))+list(csv.DictReader(open('extra.csv')))
for r in rows:
 src=Image.open(r['file']).convert('RGB')
 rect=[int(r[k]) for k in ('left','top','right','bottom')]
 scale=min(1,1100/src.height,1250/src.width)
 src.thumbnail((1250,1100))
 d=ImageDraw.Draw(src)
 d.rectangle(tuple(round(i*scale) for i in rect),outline='#11729b',width=2)
 src.save('derived/'+r['code']+'-page.jpg',quality=94)
for name,p,box,m in [('m','../sources/michael/images/092b_o.jpg',(217,35,613,163),4),('u','../../../images/183_103r_1006254.tif',(970,2024,1718,2275),2)]:
 a=Image.open(p).crop(box);g=Image.new('RGB',(a.width*m+60,a.height*m+32),'white');g.paste(a.resize((a.width*m,a.height*m),Image.Resampling.NEAREST),(60,32))
 d=ImageDraw.Draw(g);font=ImageFont.load_default(size=13)
 for n in range(0,a.width,40//m):
  d.text((n*m+60,3),str(n+box[0]),fill='black',font=font);d.line((n*m+60,20,n*m+60,31),fill='gray')
 for n in range(0,a.height,40//m):
  d.text((8,n*m+26),str(n+box[1]),fill='black',font=font);d.line((45,n*m+32,59,n*m+32),fill='gray')
 g.save('derived/'+name+'-context.png')

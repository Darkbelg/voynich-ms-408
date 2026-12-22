from prepare import resize,src,Image,ImageOps,ImageDraw,ImageFont
from pathlib import Path
import csv,hashlib
extra=[('next-U',src[0],(970,2048,1718,2240)),('next-52',Path('../sources/michael/images/092b_o.jpg'),(217,42,613,151)),('note',Path('originals/urb-58v.jpg'),(430,1410,1210,1570))]
with open('extra.csv','w') as f:
 w=csv.writer(f);w.writerow(['code','file','source_sha256','left','top','right','bottom'])
 for code,p,box in extra:
  a=Image.open(p).crop(box);a.save('derived/'+code+'.png');w.writerow([code,p,hashlib.sha256(p.read_bytes()).hexdigest(),*box])
  if code=='note':continue
  resize(resize(ImageOps.autocontrast(a.convert('L'),cutoff=(1,3)),352),836).save('derived/'+code+'-matched.png')
  b=resize(a,a.width*2);g=Image.new('RGB',(b.width,b.height+26),'white');g.paste(b,(0,26));d=ImageDraw.Draw(g)
  for i in range(0,a.width,25):
   d.text((i*2,4),str(box[0]+i),fill='black',font=ImageFont.load_default(size=13));d.line((i*2,17,i*2,25),fill='black')
  g.save('derived/'+code+'-scale.png')

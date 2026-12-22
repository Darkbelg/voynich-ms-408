"""Run inside routes, after overview and PDF extraction. No stroke segmentation."""
import csv,hashlib
from PIL import Image,ImageOps,ImageDraw,ImageFont
from positions import src
# code, centre x, upper y, lower y, 3 body rows at centre (approx), estimated short body height.
cuts=[
 ('U',1344,1838,2028,'1880 1944 2000',17),
 ('P',1372,1868,2090,'1933 2000 2063',18),
 ('W',1350,526,767,'610 668 728',18),
 ('52',415,246,350,'275 305 335',9),
 ('71',2405,450,629,'482 548 605',13),
 ('26',569,119,191,'130 155 180',9),
 ('83',154,101,129,'107 116 125',3),
 ('39',460,794,1009,'843 900 980',12),
 ('45',400,196,281,'210 237 265',12),
 ('18',575,491,628,'520 560 607',15),
 ('64',649,345,478,'369 410 451',12)]
orders=[['U','W','P','64','39','26','71','18','45','52'],['P','W','U','52','45','18','71','26','39','64']]
def resize(a,width):
 return a.resize((width,round(width*a.height/a.width)),Image.Resampling.LANCZOS)
def plate(cards,order,out):
 width=44*19
 h=max(a.height for a in cards.values())+15
 canvas=Image.new('L',(width+84,h*len(order)),231)
 d=ImageDraw.Draw(canvas);font=ImageFont.load_default(size=21)
 for i,c in enumerate(order):
  a=cards[c];y=i*h+h//2
  d.text((32,y),c,fill=25,anchor='mm',font=font)
  canvas.paste(a,(65,y-a.height//2))
 canvas.save('packets/'+out+'.png')
if __name__=='__main__':
 gray={}
 with open('key.csv','w') as f:
  w=csv.writer(f);w.writerow(['code','file','source_sha256','left','top','right','bottom','centres_y','short_body_px_approx'])
  for (c,x,t,b,ys,h),s in zip(cuts,src):
   box=(x-22*h,t,x+22*h,b)
   with Image.open(s) as im:
    assert min(box)>=0 and box[2]<=im.width and b<=im.height
    a=im.crop(box);a.save('derived/'+c+'.png')
   gray[c]=ImageOps.autocontrast(a.convert('L'),cutoff=(1,3))
   w.writerow([c,s,hashlib.sha256(s.read_bytes()).hexdigest(),*box,ys,h])
 for j,order in enumerate(orders,1):
  for stage,pitch in [('matched',8),('detail',19),('coarse',3)]:
   ids=order.copy()
   if stage=='coarse':ids.insert(5 if j==1 else 8,'83')
   cards={c:resize(resize(gray[c],44*pitch),44*19) for c in ids}
   for k,v in enumerate([ids[:3],ids[3:7],ids[7:]],1):
    plate(cards,v,str(j)+'-'+stage+'-'+str(k))

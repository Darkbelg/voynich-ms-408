from PIL import Image,ImageDraw
import csv
boxes={139:[(130,100,2500,830),(325,700,2370,1630),(95,1460,2410,2450),(160,2290,2360,3210)],140:[(630,80,2740,1090),(530,910,2720,1770),(520,1600,2710,2470),(710,2260,2690,3230)],147:[(230,660,2150,1530),(220,1370,2190,2220),(210,2010,2200,2780)],148:[(715,260,2610,1180),(720,970,2610,1810),(700,1590,2660,2200)]}
for r in csv.DictReader(open('sources/index.csv')):
 n=int(r['order'])
 with Image.open('../../../../'+r['file']) as im:
  for i,(l,t,u,b) in enumerate(boxes[n],1):
   w,h=(u-l)//2,(b-t)//2
   p=Image.new('RGB',(w+94,h+48),'white');q=im.crop((l,t,u,b)).convert('RGB');p.paste(q.resize((w,h)),(46,27))
   d=ImageDraw.Draw(p)
   for y in range(t,b,50):
    v=(y-t)//2+27
    for a in [0,w+46]:
     d.text((a+2,v-6),str(y),'black');d.line((a+35,v,a+45,v),'gray')
   for x in range(l,u,200):
    a=46+(x-l)//2;d.text((a-5,3),str(x),'black');d.line((a,18,a,26),'gray')
   p.save(f'lead/{n}-{i}.png')

from PIL import Image,ImageDraw
from pathlib import Path
import csv
g=Image.open('originals/getty.jpg')
def crop(box,angle,name):
 a=g.crop(box).rotate(angle,expand=True,resample=Image.Resampling.BICUBIC)
 a.save('figures/'+name+'.jpg',quality=97)
crop((1150,600,2110,1530),-45,'getty-detail')
crop((1950,1420,3020,2450),135,'getty-other')
crop((1280,720,2860,2340),0,'getty-core')
a=g.crop((983,426,3180,2643))
a.thumbnail((1290,1290))
a.save('figures/getty-wheel.jpg',quality=97)
p=Image.open('figures/getty-detail.jpg')
# mark only in copy on right
d=ImageDraw.Draw(p)
for j,(x,y) in enumerate([(684,744),(728,781),(703,795),(674,813),(710,916),(691,924),(669,929),(591,752),(620,753),(642,751),(600,805),(635,800),(639,844),(598,887),(617,884),(638,885),(608,922),(629,921),(609,957),(628,957),(610,995),(629,995),(614,1025),(632,1025),(623,1055)]):
 d.ellipse((x-11,y-11,x+11,y+11),outline='#005435' if j<7 else '#7031bc',width=2)
out=Image.new('RGB',(1260,790),'white')
for n,a in enumerate((Image.open('figures/getty-detail.jpg'),p)):
 out.paste(a.crop((382,387,1002,1177)),(640*n,0))
out.save('figures/getty-check.jpg',quality=97)
q=Image.open('figures/queries.jpg')
c=Image.open('figures/choices.jpg')
t=Image.open('figures/options.jpg')
out=Image.new('RGB',(1340,4*220+50),'white')
d=ImageDraw.Draw(out)
def title(x,y,s):d.text((x,y),s,fill='#1d3043',font_size=21)
def tile(sheet,n,w):
 x=(n-1)%w*381;y=(n-1)//w*220
 return sheet.crop((x,y,x+375,y+212))
for i,(ch,n,m) in enumerate([('G',26,23),('B',24,22),('E',10,18),('F',17,None)]):
 y=50+220*i
 a=ord(ch)-65
 x=a%2*550;v=a//2*132
 out.paste(q.crop((x,v,x+550,v+132)),(0,y+40))
 out.paste(tile(c,n,5),(561,y))
 if m:out.paste(tile(t if i==0 else c,m,4 if i==0 else 5),(951,y))
title(10,11,'Right wheel    /    rotated to read across')
title(565,11,'Left panel    /    proposed or closest')
title(955,11,'Middle (top) or left alternatives')
title(961,783,'Comparison outside the proposed trio')
out.save('figures/matches.jpg',quality=97)

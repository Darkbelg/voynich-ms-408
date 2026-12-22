# usage: m.py out.jpg height path[@x0,y0,x1,y1] ...   (row montage; '/' starts new row)
import sys
from PIL import Image
import os
A='./analysis/'
out,h=sys.argv[1],int(sys.argv[2])
rows=[[]]
for a in sys.argv[3:]:
    if a=='/': rows.append([]);continue
    p,_,b=a.partition('@')
    im=Image.open(A+p).convert('RGB'); s=im.size
    if b: im=im.crop(tuple(map(int,b.split(','))))
    print(p,s)
    im=im.resize((max(1,round(im.width*h/im.height)),h),Image.LANCZOS); rows[-1].append(im)
W=max(sum(i.width+10 for i in r) for r in rows)
c=Image.new('RGB',(W,(h+10)*len(rows)),'white')
for y,r in enumerate(rows):
    x=0
    for i in r: c.paste(i,(x,y*(h+10))); x+=i.width+10
c.save(A+'claim-review/packets/work/ch-k-2/'+out,quality=90); print(c.size)

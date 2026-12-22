import sys
from PIL import Image
i,out,*b=sys.argv[1:]
im=Image.open(f'packets/drawings/{i}.jpg').convert('RGB')
bs=[tuple(map(int,x.split(','))) for x in b]
ts=[]
for q in bs:
    c=im.crop(q); s=min(900/c.width,900/c.height); ts.append(c.resize((int(c.width*s),int(c.height*s)),3))
W=sum(t.width+10 for t in ts); o=Image.new('RGB',(W,900),'white'); x=0
for t in ts: o.paste(t,(x,0)); x+=t.width+10
o.save(f'packets/deckwork/zoom-a-H06-{out}.jpg')

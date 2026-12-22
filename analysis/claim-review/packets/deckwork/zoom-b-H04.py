import sys
from PIL import Image
# args: id x0,y0,x1,y1 ... -> montage of zooms, stacked
i=sys.argv[1]; im=Image.open(f'packets/drawings/{i}.jpg').convert('RGB')
t=[]
for a in sys.argv[2:]:
    b=tuple(map(int,a.split(','))); c=im.crop(b); s=900/max(c.size); t.append(c.resize((int(c.width*s),int(c.height*s)),3))
W=sum(x.width for x in t)+10*len(t); o=Image.new('RGB',(W,max(x.height for x in t)),'white'); x0=0
for x in t: o.paste(x,(x0,0)); x0+=x.width+10
o.save('packets/deckwork/zoom-b-H04.jpg')

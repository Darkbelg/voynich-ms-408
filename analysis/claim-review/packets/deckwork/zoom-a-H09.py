import sys
from PIL import Image
i=sys.argv[1]; n=sys.argv[2]; im=Image.open(f'packets/drawings/{i}.jpg')
bs=[tuple(map(int,a.split(','))) for a in sys.argv[3:]]
cs=[]
for b in bs:
    c=im.crop(b); s=900/c.size[1]; cs.append(c.resize((int(c.size[0]*s),900),3))
W=sum(c.size[0] for c in cs)+10*len(cs); o=Image.new('RGB',(W,900)); x=0
for c in cs: o.paste(c,(x,0)); x+=c.size[0]+10
o.save(f'packets/deckwork/zoom-a-H09-{n}.jpg')

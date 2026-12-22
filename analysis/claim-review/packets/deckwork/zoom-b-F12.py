import sys
from PIL import Image
i,x0,y0,x1,y1,n=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
im=Image.open(f'packets/grey/{i}.jpg').crop((x0,y0,x1,y1))
s=1500/max(im.size); im.resize((int(im.width*s),int(im.height*s)),3).save(f'packets/deckwork/zoom-b-F12-{n}.jpg')

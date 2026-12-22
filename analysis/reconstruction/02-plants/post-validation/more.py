from prepare import *
from PIL import ImageDraw
sites=[]
for l in Path('extra.txt').read_text().splitlines():
 n,x,y,X,Y=l.split()
 f=next(s for s in read('sources.csv') if s['order']==n)
 p=f'detail/{n}-{x}-{y}-{X}-{Y}.png'
 with Image.open(f['local']) as im:im.crop(tuple(map(int,(x,y,X,Y)))).save(p,compress_level=2)
 sites.append(dict(scan=n,x0=x,y0=y,x1=X,y1=Y,file=p))
write('extra.csv',sites)

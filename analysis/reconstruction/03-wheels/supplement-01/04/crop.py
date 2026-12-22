import sys,csv
from PIL import Image
n,*args=map(int,sys.argv[1:])
im=Image.open(next(r['file'] for r in csv.DictReader(open('index.csv')) if r['order']==str(n)))
if args:
 x,y,w,h=args
 im=im.crop((x,y,x+w,y+h))
else: im.thumbnail((525,670))
im.save('analysis/reconstruction/03-wheels/supplement-01/04/'+'_'.join(sys.argv[1:])+'.png')

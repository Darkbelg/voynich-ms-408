import sys,csv,pathlib
from PIL import Image
n,*a=map(int,sys.argv[1:])
im=Image.open(next(r['file'] for r in csv.DictReader(open('index.csv')) if r['order']==str(n)))
if a:
 x,y,w,h=a
 im=im.crop((x,y,x+w,y+h))
else:im.thumbnail((750,940))
im.save(pathlib.Path(__file__).with_name('_'.join(sys.argv[1:])+'.png'))

import sys,glob
from PIL import Image
n=sys.argv[1];im=Image.open(glob.glob('../../../../../../images/'+n+'_*.tif')[0]); box=(0,190,min(2590,im.width),740);im.crop(box).save(n+'T.png');print(n+'T.png',*box,file=open('notes.md','a'))

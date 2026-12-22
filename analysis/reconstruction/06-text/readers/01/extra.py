import sys,glob
from PIL import Image
for arg in sys.argv[1:]:
 n,*box=arg.split(',')
 Image.open(glob.glob('../../../../../images/'+n+'_*.tif')[0]).crop(tuple(map(int,box))).save(n+'e.png')
 with open('notes.md','a') as f:print(n+'e.png',*box,file=f)

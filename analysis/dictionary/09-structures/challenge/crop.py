from PIL import Image
from pathlib import Path
import sys
n,x,y,w,h,t=map(int,sys.argv[1:7])
im=Image.open(next(Path('images').glob(str(n)+'_*.tif'))).crop((x,y,x+w,y+h)).rotate(-t,expand=True)
if len(sys.argv)>7: im.thumbnail((int(sys.argv[7]),int(sys.argv[7])))
im.save(Path(__file__).parent/(str(n)+'c.jpg'),quality=96)

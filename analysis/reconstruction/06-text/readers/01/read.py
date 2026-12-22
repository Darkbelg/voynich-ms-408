from PIL import Image
import glob,sys
n=sys.argv[1]
im=Image.open(glob.glob('../../../../../images/'+n+'_*.tif')[0])
if n=="186": im=im.crop((0,0,2590,im.height))
w,h=im.size
im.resize((420,round(h*420/w))).save(n+'c.png')
im.crop((0,0,w,560)).save(n+'.png')

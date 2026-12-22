from PIL import Image
import glob,sys
for p in sys.argv[1:]:
 n,*b=map(int,p.split('_'))
 im=Image.open(glob.glob('../../../../../images/%s_*.tif'%n)[0])
 if b:im=im.crop(b)
 else:im.thumbnail((470,620))
 im.save(p+'.png')

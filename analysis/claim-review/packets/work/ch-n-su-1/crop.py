import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
O='./analysis/claim-review/packets/work/ch-n-su-1/'
# args: src out [x0 y0 x1 y1] maxside
s,o=sys.argv[1:3]; a=list(map(int,sys.argv[3:]))
im=Image.open('./analysis/'+s).convert('RGB'); print(o,im.size)
m=a[-1]
if len(a)==5: im=im.crop(a[:4])
f=m/max(im.size); im=im.resize((int(im.width*f),int(im.height*f)),Image.LANCZOS); im.save(O+o+'.jpg',quality=92)

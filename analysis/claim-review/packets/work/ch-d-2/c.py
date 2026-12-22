import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
src,x0,y0,x1,y1,w,out=sys.argv[1:8]
im=Image.open(src).convert('RGB')
b=[int(v) for v in (x0,y0,x1,y1)]
if b[2]==0: b=[0,0,*im.size]
im=im.crop(b); w=int(w); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
im.save('./analysis/claim-review/packets/work/ch-d-2/'+out,quality=88); print(out,im.size)

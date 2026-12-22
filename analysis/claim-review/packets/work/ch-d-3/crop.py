import sys
from PIL import Image
import glob
Image.MAX_IMAGE_PIXELS=None
def crop(scan,b,name,w=None):
    im=Image.open(glob.glob(f'./images/{scan:03d}_*.tif')[0]).convert('RGB').crop(b)
    if w: im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    im.save(f'./analysis/claim-review/packets/work/ch-d-3/{name}.jpg',quality=92)
if __name__=='__main__':
    a=sys.argv; crop(int(a[1]),tuple(map(int,a[2].split(','))),a[3],int(a[4]) if len(a)>4 else None)

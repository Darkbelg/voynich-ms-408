import sys,glob
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R='./'
def crop(scan,box,name,maxw=1600,up=1):
    im=Image.open(glob.glob(R+f'images/{scan}_*')[0]).convert('RGB').crop(box)
    s=min(up,maxw/im.width,maxw/im.height)
    if s!=1: im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    im.save(R+f'analysis/claim-review/packets/work/ch-l-7/{name}.jpg',quality=92); print(name,im.size)
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,s,b,u=a.split(':'); crop(int(s),tuple(map(int,b.split(','))),n,up=float(u))

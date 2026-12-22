from fs import *
from PIL import ImageOps, ImageFilter
def e(s,b,n,edge=1500):
    im=Image.open(scan_file(s)).convert('L').crop(b).filter(ImageFilter.GaussianBlur(1.2)); im=ImageOps.autocontrast(im,cutoff=1); fit(im,edge).save(W/n,quality=88)
e(180,[7150,2500,7800,3010],'e213stem.jpg'); e(180,[6820,2950,7900,3330],'e213root.jpg')

import sys; sys.path.insert(0,'tools')
from look import scan_file
from PIL import Image, ImageOps, ImageFilter
D='packets/work/b-place1-03/'
def e(n,b,o,ch='R'):
    im=Image.open(scan_file(n)).crop(b).convert('RGB')
    s=min(4,1400/max(im.size)); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    c=im.split()['RGB'.index(ch)].filter(ImageFilter.GaussianBlur(3))
    c=ImageOps.autocontrast(c,cutoff=1).convert('RGB')
    w=Image.new('RGB',(im.width*2+10,im.height)); w.paste(im,(0,0)); w.paste(c,(im.width+10,0)); w.save(D+o,quality=88)
e(162,(2965,1390,3145,1650),'e1007.jpg')
e(176,(445,1540,670,1660),'e1038top.jpg'); e(176,(470,1640,660,1780),'e1038up.jpg'); e(176,(470,1840,690,2150),'e1038low.jpg')
e(162,(2900,690-130,3100,650),'e1100low.jpg','B') if 0 else e(162,(2900,570,3100,680),'e1100low.jpg','B')
e(162,(2920,370,3060,480),'e1100up.jpg','B')
e(180,(4620,3110,4800,3200),'e1029a.jpg'); e(180,(4800,3110,4960,3200),'e1029b.jpg')
e(180,(5250,1300,5560,1720),'e1180.jpg')

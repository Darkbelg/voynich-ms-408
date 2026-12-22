import math
from PIL import Image
im=Image.open('../../images/125_69r_1006198.tif').convert('RGB');px=im.load()
cx,cy=1242,1746
W=3600
o=Image.new('RGB',(W,760));p=o.load()
for t in range(W):
    a=2*math.pi*t/W;s=math.sin(a);c=math.cos(a)
    for k in range(760):
        r=1090-k;p[t,k]=px[max(0,int(cx+r*s+.5)),int(cy-r*c+.5)]
o2=Image.new('RGB',(1800,1520));o2.paste(o.crop((0,0,1800,760)),(0,0));o2.paste(o.crop((1800,0,3600,760)),(0,760));o2.save('packets/work/b31-p69.jpg',quality=90)

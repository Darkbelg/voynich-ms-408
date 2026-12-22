import math
from PIL import Image
im=Image.open('../../images/114_57v_1006187.tif').convert('RGB');px=im.load()
cx,cy=1738,1459
W=7600
o=Image.new('RGB',(W,620));p=o.load()
for t in range(W):
    a=2*math.pi*t/W;s=math.sin(a);c=math.cos(a)
    for k in range(620):
        r=1130-k;p[t,k]=px[int(cx+r*s+.5),int(cy-r*c+.5)]
for q in range(4): o.crop((q*1900,0,(q+1)*1900,620)).save(f'packets/work/b31-polar{q}.jpg',quality=90)

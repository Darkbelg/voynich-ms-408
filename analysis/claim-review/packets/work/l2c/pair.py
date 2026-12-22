# side by side: pair.py out H  scan x0 y0 x1 y1 [m|r|-]  scan ...
import sys
sys.path.insert(0,'tools')
from look import scan_file
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
out,H=sys.argv[1],int(sys.argv[2]); a=sys.argv[3:]
ims=[]
for i in range(0,len(a),6):
    im=Image.open(scan_file(a[i])).convert('RGB').crop([int(v) for v in a[i+1:i+5]])
    if a[i+5]=='m': im=im.transpose(0)
    if a[i+5]=='r': im=im.rotate(180)
    ims.append(im.resize((round(im.width*H/im.height),H),1))
W=sum(i.width+12 for i in ims)
o=Image.new('RGB',(W,H),'magenta'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+12
o.save('packets/work/l2c/'+out,quality=90); print(o.size)

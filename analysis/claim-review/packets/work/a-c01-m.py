# montage of 2x crops from tiles: NAME tile,cx,cy ...
import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; h=int(sys.argv[2]); it=sys.argv[3:]
c=4; r=-(-len(it)//c); W=490
M=Image.new('RGB',(c*W,r*W),'white'); d=ImageDraw.Draw(M)
for i,s in enumerate(it):
    t,x,y=s.split(',');x=int(x);y=int(y)
    im=Image.open(f'packets/questions/counts/{t}-plain.jpg').convert('RGB').crop((x-h,y-h,x+h,y+h)).resize((W-6,W-6),Image.LANCZOS)
    M.paste(im,(i%c*W,i//c*W)); d.text((i%c*W+5,i//c*W+5),str(i+1)+' '+s,fill='blue')
M.save('packets/work/'+out,quality=88)

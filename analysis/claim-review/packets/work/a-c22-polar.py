from PIL import Image, ImageDraw
import math
im=Image.open('packets/work/a-c22-wheel.jpg').convert('RGB');print(im.size)
s=2; big=im
cx,cy=960,964
def strip(a0,a1,ppd=26,r0=230,r1=900,rs=1.6):
    W=int((a1-a0)*ppd);H=int((r1-r0)*rs)
    o=Image.new('RGB',(W,H+20))
    n=0
    mesh=[]
    st=26
    for x in range(0,W,st):
        for y in range(0,H,H):
            def p(X,Y):
                t=math.radians(a0+X/ppd);r=r1-Y/rs
                return cx+r*math.sin(t),cy-r*math.cos(t)
            q=p(x,y)+p(x,y+H)+p(x+st,y+H)+p(x+st,y)
            mesh.append(((x,y,x+st,y+H),q))
    o=o.transform(o.size,Image.MESH,[]) if 0 else im.transform((W,H+20),Image.MESH,mesh,Image.BICUBIC)
    d=ImageDraw.Draw(o)
    for k in range(int(a0),int(a1)+1,5): d.line([((k-a0)*ppd,H),((k-a0)*ppd,H+20)],fill=(255,0,0),width=3); d.text(((k-a0)*ppd+4,H+4),str(k%360),fill=(255,0,0))
    return o
for i in range(6): strip(i*60-3,i*60+63).save(f'packets/work/a-c22-polar{i}.png')

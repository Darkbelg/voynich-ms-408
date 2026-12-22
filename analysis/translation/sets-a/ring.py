from crops import *
import math
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def unwrap(scan,center,outer,inner,starts,step=18):
    cx,cy=center
    src=Image.open(R/rows[scan]['file'])
    pix=src.load()
    for start in starts:
        im=Image.new("RGB",(step*100,outer-inner+40),"white")
        put=im.load()
        for u in range(im.width):
            t=math.radians(start+u/step)
            dx,dy=math.sin(t),-math.cos(t)
            for v in range(40,im.height):
                r=outer+40-v
                x,y=round(cx+r*dx),round(cy+r*dy)
                if 0<=x<src.width and 0<=y<src.height:put[u,v]=pix[x,y]
        d=ImageDraw.Draw(im)
        for i in range(100):
            x=i*step
            if (i+start)%5==0:d.text((x,22),str((i+start)%360),anchor='mb',font=font,fill="black")
            d.line((x,38,x,28 if (i+start)%5==0 else 34),fill="black")
        im.save(D/f'{scan}-q{(start+5)//90}.png')
if __name__=='__main__':
    unwrap(125,(1230,1750),1110,630,[-5,85,175,265])
    unwrap(126,(4067,1723),337,106,[-5,85,175,265],step=13)

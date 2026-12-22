from prepare import *
import numpy as np
start={183:465,184:730,185:480,186:570,191:460,192:600,193:410,194:680,195:410,196:645,197:380,198:950,199:355,200:505,201:325,202:640,203:340,204:550,205:315}
def desk(s):
 x,X=safe[s]
 im=Image.new('RGB',(X-x,3300),'white')
 for y in range(100,3000,400):
    a=Image.open(f'plates/{s}-{y}.png')
    im.paste(a.crop((50,24,X-x+50,a.height-24)),(0,y-100))
 return im
def peaks(a,u):
 b=np.array(a.crop((u,0,u+350,a.height)).convert('L'),dtype=float)
 m=b.mean(axis=1)
 back=np.convolve(np.pad(m,50,mode='edge'),np.ones(101)/101,'valid')
 sig=np.maximum(0,(back[:,None]-b)-23).mean(axis=1)
 sig=np.convolve(sig,np.ones(13)/13,'same')
 ys=[]
 for y in np.argsort(-sig):
    if 40<y<3200 and sig[y]>2 and all(abs(y-p)>40 for p in ys):ys.append(int(y))
 return sorted(y+100 for y in ys)
if __name__=='__main__':
 with open('candidate.txt','w') as f:
  for i,s in enumerate(safe):
    x,X=safe[s];a=desk(s);ys=peaks(a,start[s]-x)
    print(s,*ys,file=f)
    if i%4==0:sheet=Image.new('RGB',(1720,1690),'white')
    d=ImageDraw.Draw(sheet);u=i%4*430
    left=max(x,start[s]-260)
    sheet.paste(a.crop((left-x,0,left+680-x,3300)).resize((340,1650)),(u+68,30))
    d.text((u+100,3),f'{s} x={left}',fill='black',font_size=21)
    for k,y in enumerate(ys):
        v=(y-100)//2+30
        d.text((u,v),f'{k+1} {y}',fill='black',font_size=13,anchor='lm')
        d.line((u+54,v,u+77,v),fill='red');d.line((u+400,v,u+418,v),fill='red')
    if i%4==3 or s==205:sheet.save('lane-%s.jpg'%(i//4),quality=94)

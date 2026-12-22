import sys
from PIL import Image, ImageOps
sys.path.insert(0,'./analysis/claim-review/tools')
import look
W=look.WORK
def st(name,n,b,chs,w=1000):
    im=Image.open(look.scan_file(n)).convert('RGB').crop(b);ims=[im]
    for ch in chs: ims.append(ImageOps.autocontrast(im.getchannel(ch),cutoff=1).convert('RGB'))
    ims=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in ims]
    cols=2; h=ims[0].height
    c=Image.new('RGB',(w*cols+8,(h+8)*((len(ims)+1)//2)),'white')
    for k,i in enumerate(ims): c.paste(i,((k%2)*(w+8),(k//2)*(h+8)))
    c.save(W/name,quality=90);print(name,c.size)
st('l-1-z26oval.jpg',176,(460,2335,700,2460),'BRG')
st('l-1-z40.jpg',180,(5230,1380,5500,1620),'GRB',900)
st('l-1-z41.jpg',180,(5230,2160,5560,2500),'GRB',900)
st('l-1-z25r.jpg',176,(480,1860,760,2010),'RGB')
st('l-1-z42r.jpg',181,(330,1240,600,1350),'BR')
st('l-1-z42n.jpg',181,(290,980,600,1290),'RB',900)
st('l-1-z22.jpg',175,(260,2610,530,2860),'RG',900)
st('l-1-z24.jpg',176,(430,1000,670,1100),'RGB')
st('l-1-z38.jpg',180,(2900,2050,3160,2280),'RG',900)

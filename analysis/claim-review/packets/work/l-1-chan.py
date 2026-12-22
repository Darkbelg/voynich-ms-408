import sys
from PIL import Image, ImageOps
sys.path.insert(0,'./analysis/claim-review/tools')
import look
W=look.WORK
def tile(name,items,h=900):
    ims=[]
    for n,b,ch in items:
        im=Image.open(look.scan_file(n)).convert('RGB').crop(b)
        g=ImageOps.autocontrast(im.getchannel(ch),cutoff=1).convert('RGB')
        for x in (im,g):
            ims.append(x.resize((round(x.width*h/x.height),h),Image.LANCZOS))
    c=Image.new('RGB',(sum(i.width+8 for i in ims),h),'white');x=0
    for i in ims: c.paste(i,(x,0));x+=i.width+8
    c.save(W/name,quality=90);print(name,c.size)
tile('l-1-c1.jpg',[(180,(2848,214,3112,874),'R'),(180,(2850,1010,3160,1710),'R'),(180,(2850,1780,3200,2540),'R')],1100)
tile('l-1-c2.jpg',[(175,(225,225,602,876),'R'),(175,(250,1048,573,1616),'R')],1100)
tile('l-1-c3.jpg',[(175,(205,1625,602,2251),'R'),(175,(205,2365,577,3008),'R')],1100)
tile('l-1-c4.jpg',[(176,(334,201,679,944),'R'),(176,(374,936,715,1547),'R')],1100)
tile('l-1-c5.jpg',[(176,(406,1531,751,2218),'R'),(176,(410,2291,735,2905),'R')],1100)
tile('l-1-c6.jpg',[(180,(5212,290,5540,983),'R'),(180,(5216,1121,5552,1819),'G'),(180,(5212,1840,5561,2743),'G')],1100)
tile('l-1-c7.jpg',[(181,(243,413,641,1660),'B'),(181,(243,1460,718,2512),'B')],1300)

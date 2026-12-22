from sources import *
import numpy as np
def anchors(s,a):
    # Local dark excess over sliding background, 420 pixel wide central strip
    x=990
    b=np.asarray(a.crop((x,0,x+420,3400)).convert('L'),dtype=float)
    m=b.mean(axis=1)
    back=np.convolve(np.pad(m,50,mode='edge'),np.ones(101)/101,'valid')
    sig=np.maximum(0,(back[:,None]-b)-20).mean(axis=1)
    sig=np.convolve(sig,np.ones(13)/13,'same')
    peaks=[]
    for y in np.argsort(-sig):
        if 110<y<3300 and sig[y]>2 and all(abs(y-p)>44 for p in peaks):peaks.append(int(y))
    return sorted(peaks)
if __name__=='__main__':
    with open('lead/anchors.txt','w') as f:
        for i,s in enumerate(ok[:19]):
            a=Image.open(original(s))
            peaks=anchors(s,a)
            print(s,len(peaks),peaks[:3],peaks[-3:])
            print(s,*peaks,file=f)
            if i%6==0:sheet=Image.new('RGB',(1740,1730),'white')
            x=i%6*290
            sheet.paste(a.crop((990,0,1410,3400)).resize((210,1700)),(x+70,25))
            d=ImageDraw.Draw(sheet)
            d.text((x+120,1),str(s),fill='black',font_size=18)
            for k,y in enumerate(peaks):
                d.text((x+1,18+y//2),f'{k+1} {y}',fill='black',font_size=13)
                d.line((x+59,25+y//2,x+75,25+y//2),fill='red')
                d.line((x+275,25+y//2,x+288,25+y//2),fill='red')
            if i%6==5 or s==205:sheet.save('lead/rows-%s.jpg'%(i//6),quality=94)

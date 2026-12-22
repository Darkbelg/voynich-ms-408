from PIL import Image, ImageOps, ImageFilter
import sys
d='packets/work/'
ims=[]
for n in ['1007a','1054a','1054b','1130b','1001b','1130a']:
    im=Image.open(d+'a06-%s.jpg'%n).convert('RGB')
    r=im.split()[0].filter(ImageFilter.GaussianBlur(2.5))
    w,h=r.size
    c=r.crop((int(w*.12),int(h*.05),int(w*.88),int(h*.95)))
    c=ImageOps.autocontrast(c,cutoff=1); c=c.resize((600,int(600*c.height/c.width)))
    ims.append(c)
W=Image.new('L',(1800,max(i.height for i in ims[:3])+max(i.height for i in ims[3:])))
y=0
for k in (0,3):
    for j,i in enumerate(ims[k:k+3]): W.paste(i,(600*j,y))
    y+=max(i.height for i in ims[k:k+3])
W.save(d+'a06-enh.jpg'); print(W.size)

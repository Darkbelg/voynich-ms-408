import sys
from PIL import Image, ImageDraw, ImageFont
T='./analysis/cappelli/work/tiles/'
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
out=sys.argv[1]; specs=sys.argv[2:]; ims=[]
for s in specs:
    name,*box=s.split(':'); im=Image.open(T+name+'.jpg').convert('RGB')
    if box: im=im.crop(tuple(map(int,box[0].split(','))))
    sc=1050/im.width if im.width>1050 else 1.0
    im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS); ims.append((s,im))
H=sum(i.height+32 for _,i in ims); S=Image.new('RGB',(1070,H),(255,255,255)); d=ImageDraw.Draw(S); y=0
for s,i in ims: d.text((5,y+3),s,fill=(200,0,0),font=font); y+=30; S.paste(i,(10,y)); y+=i.height+2
S.save(out); print(out,S.size)

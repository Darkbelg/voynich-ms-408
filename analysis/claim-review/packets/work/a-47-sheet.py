import sys
from PIL import Image, ImageDraw
out,cols,w,h,*ids=sys.argv[1:]; cols,w,h=int(cols),int(w),int(h)
rows=(len(ids)+cols-1)//cols; S=Image.new('RGB',(cols*w,rows*(h+20)),'white'); d=ImageDraw.Draw(S)
for i,n in enumerate(ids):
    im=Image.open(f'a-47-{n}.jpg'); im.thumbnail((w-6,h-6)); x,y=(i%cols)*w,(i//cols)*(h+20); S.paste(im,(x,y+18)); d.text((x+4,y+2),n,fill='black')
S.save(out,quality=88)

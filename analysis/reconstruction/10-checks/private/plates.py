from pathlib import Path
import csv
from PIL import Image,ImageDraw,ImageFont
def plate(im,name,box,scale):
    l,t,r,b=box
    crop=im.crop(box)
    w,h=crop.width*scale,crop.height*scale
    out=Image.new('RGB',(w+88,h+56),'white')
    out.paste(crop.resize((w,h),Image.Resampling.NEAREST),(44,28))
    d=ImageDraw.Draw(out)
    for i in range(l,r,10):
        x=44+(i-l)*scale
        for y,s in ((28,-1),(27+h,1)):
            d.line((x,y,x,y+s*(9 if i%50==0 else 4)),fill='black')
            if i%50==0: d.text((x,y+s*17),str(i),fill='black',anchor='mm',font=ImageFont.load_default(size=13))
    for j in range(t,b,10):
        y=28+(j-t)*scale
        for x,s in ((44,-1),(43+w,1)):
            d.line((x,y,x+s*(8 if j%50==0 else 4),y),fill='black')
            if j%50==0: d.text((x+s*24,y),str(j),fill='black',anchor='mm',font=ImageFont.load_default(size=12))
    out.save(name+'.png')
if __name__=='__main__':
    plate(Image.open('controls/page-000.png'),'controls/K',(100,730,1150,1030),2)

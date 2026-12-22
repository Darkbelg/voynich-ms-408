"""Run from analysis/historical-controls after staging the two published images (see sources.md)."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import subprocess
p=Path("sources")
subprocess.run(["pdfimages","-f","6","-l","6","-png",str(p/"riva.pdf"),str(p/"riva")],check=True)
for label,src,rect,scale,lines in [
    ('A',p/'riva-000.png',(120,120,1050,540),2,[305,435]),
    ('B',p/'excerpt.jpg',(0,0,800,195),3,[30,54]),
    ('C',Path('../../images/010_4v_1006083.tif'),(550,315,1680,805),1,[485,565])]:
    im=Image.open(src).convert("RGB")
    if label=='C':
        thumb=im.copy()
        thumb.thumbnail((830,1100))
        thumb.save('blind/C-context.png')
    if label=='A': im.thumbnail((810,1100));im.save('blind/A-context.png'); im=Image.open(src).convert("RGB")
    if label=='B': im.save('blind/B-context.png')
    x0,y0,x1,y1=rect
    crop=im.crop(rect)
    crop.save(f'blind/{label}.png')
    w,h=crop.width*scale,crop.height*scale
    out=Image.new('RGB',(w,h+60),'white')
    out.paste(crop.resize((w,h),Image.Resampling.NEAREST),(0,30))
    d=ImageDraw.Draw(out)
    step=50 if scale==1 else 20
    for i in range(x0,x1,10):
        x=(i-x0)*scale
        for y,s in [(30,-1),(30+h,1)]:
            d.line((x,y,x,y+s*(11 if (i-x0)%step==0 else 5)),fill='black')
            if (i-x0)%step==0:
                d.text((max(10,x),y+s*20),str(i),fill='black',anchor='mm',font=ImageFont.load_default(size=13))
    out.save(f'blind/{label}-scale.png')

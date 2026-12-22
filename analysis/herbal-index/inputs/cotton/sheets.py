from PIL import Image,ImageDraw
from pathlib import Path
src=Path('analysis/reproductive-tests/05-recipes/originals/vit')
for start in [1,29,53,77,101,125,149,173,208,243,278]:
    narrow=start==1 or start>=173
    cols,rows,w,h=(7,5,160,190) if narrow else (4,6,260,305)
    end=29 if start==1 else min(start+cols*rows,303)
    out=Image.new("RGB",(w*cols,h*rows),'white')
    d=ImageDraw.Draw(out)
    for num in range(start,end):
        with Image.open(src/f'{num:03}.jpg') as page:
            x=(num-start)%cols*w
            y=(num-start)//cols*h
            if narrow: page.thumbnail((w-2,h-15))
            else: page=page.resize((round(page.width/3.6),round(page.height/3.6)))
            out.paste(page,(x,y+15))
            d.text((x+1,y),str(num),'black')
            if not narrow:
                for k in range(1,11):
                    t=round(k*100/3.6)
                    if k<=8:d.text((x+t-3,y),str(k),'red')
                    d.text((x+242,y+t+8),str(k),'red')
    out.save(f'/tmp/cotton{start}.jpg',quality=90)

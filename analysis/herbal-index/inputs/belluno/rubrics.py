"""Generate optional colour-filtered leads for checking red captions in context."""
from PIL import Image,ImageChops,ImageDraw
from pathlib import Path
out=Path(__file__).parent
D=Path('analysis/garda-languages/books/originals')
def intervals(a,thresh,gap):
    last=None
    for i,c in enumerate(a):
        if c<=thresh:continue
        if last is None: start=i
        elif i-last>gap:
            yield start,last+1
            start=i
        last=i
    if last is not None:yield start,last+1
for n in range(19,276,24):
    sheet=Image.new('RGB',(1540,2200),'white')
    draw=ImageDraw.Draw(sheet)
    x=y=0
    for i in range(n,min(n+24,276)):
        im=Image.open(D/f'belluno-{i:03}.jpg')
        r,g,b=im.split()
        mask=ImageChops.subtract(r,g).point(lambda x:255 if x>52 else 0)
        mask.paste(0,(0,0,45,1024))
        mask.paste(0,(im.width-50,0,im.width,1024))
        for t,h in intervals(mask.resize((1,1024),Image.Resampling.BOX).tobytes(),1,4):
            if not 6<h-t<52:continue
            block=mask.crop((0,t,im.width,h))
            for l,w in intervals(block.resize((im.width,1),Image.Resampling.BOX).tobytes(),1,23):
                if w-l<27 or w-l>365:continue
                crop=im.crop((l-24,t-12,w+22,h+12))
                if x+crop.width+50>1540: x=0;y+=77
                draw.text((x,y),f'{i}\n{l}\n{t}',fill='black')
                sheet.paste(crop,(x+33,y))
                x+=crop.width+48
    sheet.crop((0,0,1540,min(y+77,2200))).save(out/f'rubric-{n}.jpg',quality=95)

"""Generate disposable contextual review plates from local ordinary Yale TIFFs."""
from base import *
from PIL import Image,ImageDraw,ImageFont
font=ImageFont.truetype('DejaVuSans.ttf',14)
for s in scans:
    im=Image.open(root/photos[s]['file'])
    thumb=im.resize((im.width//3,im.height//3))
    draw=ImageDraw.Draw(thumb)
    for i,r in figs.items():
        if r['scan']!=s:continue
        x,y,u,v=[p//3 for p in box(r['box'])]
        draw.text(((x+u)//2,y), str(i),font=font,fill='black',stroke_width=2,stroke_fill='white',anchor='mt')
        if old[i]['box']!='-':
            x,y,u,v=[p//3 for p in box(old[i]['box'])]
            draw.rectangle((x,y,u,v),outline='darkblue' if old[i]['confidence']=='clear' else 'darkred')
            draw.text(((x+u)//2,v), str(i),font=font,fill='darkblue' if old[i]['confidence']=='clear' else 'darkred',stroke_width=2,stroke_fill='white',anchor='mt')
    thumb.save('/tmp/mslabels'+s+'.jpg',quality=90)

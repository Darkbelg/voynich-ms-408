"""Replace unsupported en dash and multiplication glyphs in the caption band only."""
from blind import *
keys=records(here/'key.jsonl')
cards=here/'cards'
font=ImageFont.load_default(size=15)
for a in keys:
    dest=cards/a['code']
    card=Image.open(dest.with_suffix('.jpg'))
    draw=ImageDraw.Draw(card)
    draw.rectangle((0,217,959,242),fill='#f5f3ed')
    for side,offset,k in [('A',0,'left'),('B',480,'right')]:
        x,y,X,Y=a[k]['box']
        n=a[k]['scan']
        w,h=Image.open(str(dest)+side+'.png').size
        draw.text((offset+15,221),f'{side}   {n}   ({x},{y})-({X},{Y})   {w} x {h}',font=font,fill='#1d2953')
    card.save(dest.with_suffix('.jpg'),quality=98)
render()

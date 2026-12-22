"""Show the reference photographs only after completing the first reading."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
path=Path(__file__).resolve().parent
lex=path.parent/'07-lexicon'
refs=json.loads((lex/'entries.js').read_text()[16:-2])
sheet=Image.new('RGB',(4*405,14*140),'white')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',19)
for i,a in enumerate(refs):
    im=Image.open(lex/a['examples'][0]['boxImage']['src'])
    im.thumbnail((397,110))
    x,y=i%4*405,i//4*140
    draw.text((x+4,y),a['id'],font=font,fill='black')
    sheet.paste(im,(x+4,y+24))
sheet.save(path/'anchors.jpg',quality=96)

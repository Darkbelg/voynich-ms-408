"""Generate working contact sheets within this folder."""
from pathlib import Path
from PIL import Image,ImageDraw
D=Path('analysis/garda-languages/books/originals')
out=Path(__file__).parent
for n in range(1,332,42):
    sheet=Image.new('RGB',(1400,6*274),'white')
    draw=ImageDraw.Draw(sheet)
    for i in range(n,min(n+42,332)):
        with Image.open(D/f'belluno-{i:03}.jpg') as im:
            im.thumbnail((200,256))
            x=(i-n)%7*200
            y=(i-n)//7*274
            sheet.paste(im,(x,y+18))
            draw.text((x+4,y+2), str(i),fill='black')
    sheet.save(out/f'sheet-{n}.jpg',quality=90)

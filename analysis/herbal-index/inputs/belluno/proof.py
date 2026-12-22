"""Generate optional comparison sheets cropped exactly as in the TSV."""
from PIL import Image,ImageDraw
from pathlib import Path
import csv
D=Path('analysis/herbal-index/inputs/belluno')
rows=list(csv.DictReader(D.with_suffix('.tsv').open(),delimiter='\t'))
for n in range(0,len(rows),80):
    sheet=Image.new('RGB',(1400,8*200),'white')
    draw=ImageDraw.Draw(sheet)
    for j,row in enumerate(rows[n:n+80]):
        with Image.open(row['image']) as im:
            if row['box']:
                im=im.crop(tuple(map(int,row['box'].split(','))))
            im.thumbnail((140,180))
            x=j%10*140
            y=j//10*200
            sheet.paste(im,(x,y+18))
            draw.text((x+4,y+2),row['id'][8:]+' '+row['label'][:14],fill='black')
    sheet.save(D/f'proof-{n}.jpg',quality=90)

from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw
root=Path('../../../..')
index=list(csv.DictReader(open(root/'index.csv')))
sheets=[int(r['scan']) for r in csv.DictReader(open('../split.csv')) if r['split']=='test']
out=Image.new('RGB',(7*250,4*355),'white')
for i,s in enumerate(sheets):
    row=index[s-1]
    src=root/row['file']
    assert hashlib.sha256(src.read_bytes()).hexdigest()==row['sha256']
    im=Image.open(src).convert('RGB')
    im.thumbnail((680,920))
    im.save(f'packet/{s:03}-context.png')
    im.thumbnail((245,330))
    x,y=250*(i%7),355*(i//7)
    out.paste(im,(x,y+20))
    ImageDraw.Draw(out).text((x,y),str(s)+' '+row['width']+' '+row['height'],fill='black')
out.save('overview.png')

"""Small contextual crops of the ordinary colour photographs, original pixels."""
import csv, hashlib
from pathlib import Path
from PIL import Image
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
with (ROOT/'index.csv').open() as f:
    source={int(r['order']):r for r in csv.DictReader(f)}
for n,boxes in [(83,[(250,1030,2450,1890),(385,1410,2240,1600)]),(202,[(55,850,2050,1510),(320,1050,1210,1320)])]:
    fn=ROOT/source[n]['file']
    assert hashlib.sha256(fn.read_bytes()).hexdigest()==source[n]['sha256']
    with Image.open(fn) as im:
        for name,box in zip(['context','row'],boxes):im.crop(box).save(HERE/f'{name}-{n}.png')
    if n==202:
        with Image.open(fn) as im:
            detail=Image.new("RGB",(920,920),"white")
            detail.paste(im.crop((560,1160,640,1240)).resize((880,880)),(20,20))
            from PIL import ImageDraw
            pencil=ImageDraw.Draw(detail)
            for x in range(560,640,20):
                xx=20+(x-560)*11
                for yy in (0,906):pencil.text((xx-12,yy),str(x),fill='black')
                for yy in (12,900):pencil.line((xx,yy,xx,yy+5 if yy==900 else yy+7),fill='black')
            for y in range(1160,1240,20):pencil.text((0,13+(y-1160)*11),str(y),fill='black')
            detail.save(HERE/'detail-202.png')

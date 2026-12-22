"""Generate lossless sections of the ordinary colour TIFFs."""
from PIL import Image
from pathlib import Path
import csv,hashlib
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
with (ROOT/'index.csv').open() as f:
    files={int(r['order']):r for r in csv.DictReader(f)}
for n,boxes in [(138,[(300,680,2740,1500),(1160,990,2660,1255)]),(155,[(170,320,2620,1190),(250,638,2260,885)])]:
    fn=ROOT/files[n]['file']
    assert hashlib.sha256(fn.read_bytes()).hexdigest()==files[n]['sha256']
    with Image.open(fn) as im:
        for name,box in zip(['context','row'],boxes):im.crop(box).save(HERE/f'{name}-{n}.png')
    if n==155:
        from PIL import ImageDraw
        with Image.open(fn) as im:
            detail=Image.new("RGB",(1800,840),"white")
            detail.paste(im.crop((1760,740,1980,840)).resize((1760,800)),(20,20))
            pen=ImageDraw.Draw(detail)
            for x in range(1760,1980,20):
                xx=20+(x-1760)*8
                for yy in (0,826):pen.text((xx-12,yy),str(x),fill='black')
                for yy in (12,820):pen.line((xx,yy,xx,yy+5 if yy==820 else yy+7),fill='black')
            for y in range(740,840,20):pen.text((0,13+(y-740)*8),str(y),fill='black')
            detail.save(HERE/'detail-155.png')

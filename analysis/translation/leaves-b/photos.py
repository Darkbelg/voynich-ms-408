"""Generate contact sheets for the visual survey. Restrict index to identifiers and geometry."""
import csv,hashlib,sys
from PIL import Image,ImageDraw
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
HERB=ROOT/'analysis/herbal-index'
index={int(r['order']):r for r in csv.DictReader(open(ROOT/'index.csv'))}
def reg():
    for r in csv.DictReader(open(HERB/'voynich.tsv'),delimiter='\t'):
        if r['id'].startswith('F'):
            yield int(r['id'][1:]),dict(id=r['id'],folio=r['folio'],scan=int(r['scan']),box=tuple(map(int,r['box'].split(','))))
plants=dict(reg())
assert len(plants)==238
def contact(ids,fn,size=330,cols=5,yale=False):
    out=Image.new("RGB",(cols*size,((len(ids)+cols-1)//cols)*(size+18)),"white")
    draw=ImageDraw.Draw(out)
    last=None
    for j,k in enumerate(ids):
        r=plants[k]
        if yale:
            if last!=r['scan']:
                last=r['scan']
                file=ROOT/index[last]['file']
                assert hashlib.sha256(file.read_bytes()).hexdigest()==index[last]['sha256']
                master=Image.open(file)
            src=master.crop(r['box'])
        else:
            src=Image.open(HERB/f"views/{r['id']}.jpg")
        src.thumbnail((size-4,size-4),Image.Resampling.LANCZOS)
        x=size*(j%cols)
        y=(size+18)*(j//cols)
        out.paste(src,(x+(size-src.width)//2,y+18+(size-src.height)//2))
        draw.text((x+4,y),r['id']+'   '+r['folio']+'   '+str(r['box']),fill='black')
    out.save(HERE/fn,quality=95)
if __name__=='__main__':
    for i in range(0,len(plants),20):contact(list(plants)[i:i+20],f'overview-{i//20+1:02}.jpg')

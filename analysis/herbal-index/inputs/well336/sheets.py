"""Generate temporary contact sheets and small magnified strips to inspect visually."""
import csv
from pathlib import Path
from PIL import Image,ImageDraw,ImageOps

here=Path(__file__).parent
files=sorted((here/'pages').glob('*.jpg'))
assert len(files)==221
def get(p):
    return Image.open(files[p-1])
def sheet(pp,name,tile=(215,287),cols=6,boxes=None):
    w,h=tile
    t=Image.new('RGB',(w*cols,(h+17)*((len(pp)+cols-1)//cols)),'white')
    d=ImageDraw.Draw(t)
    for i,p in enumerate(pp):
        im=get(p)
        if boxes:
            im=im.crop(boxes[p])
        im.thumbnail(tile)
        x=i%cols*w
        y=i//cols*(h+17)
        t.paste(im,(x,y+17))
        d.text((x+1,y),str(p),fill='black')
    t.save('/tmp/well336'+str(name)+'.jpg',quality=92)
def headers():
    for p in range(6,212,30):
        t=Image.new('RGB',(1410,15*118),'white')
        d=ImageDraw.Draw(t)
        for i,q in enumerate(range(p,min(p+30,212))):
            x=175 if q%2 else 32
            im=get(q).crop((x,43,x+333,123)).convert('L')
            im=ImageOps.autocontrast(im,cutoff=(0.2,0.2)).resize((643,116))
            X=i%2*705
            Y=i//2*118
            d.text((X+4,Y+47),str(q),fill='red')
            t.paste(im,(X+45,Y))
        t.save('/tmp/well336top'+str(p)+'.jpg',quality=96)
def crops():
    boxes={int(row['id'].split('-')[1]):tuple(map(int,row['box'].split(',')))
           for row in csv.DictReader(here.with_suffix('.tsv').open(),delimiter='\t')}
    for i in range(0,len(boxes),56):
        sheet(list(boxes)[i:i+56],'crop'+str(i),tile=(174,208),cols=8,boxes=boxes)
if __name__=='__main__':
    for i in range(0,221,30):
        sheet(range(i+1,min(i+31,222)),i+1)
    headers()
    crops()

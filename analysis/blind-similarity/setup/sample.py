from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np,csv,hashlib
R=Path('../..')
index={r['yale_label']:r for r in csv.DictReader(open(R/'index.csv'))}
def read(p):return list(csv.DictReader(open(p)))
def write(p,rows):
    with open(p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def process(im,kind):
    lum=np.array(im.convert("L"),dtype='float32')
    d=np.percentile(lum,90)-lum
    q=Image.fromarray(np.clip(255-(d-(15 if kind=='text' else 9))*3.4,0,255).astype('uint8'))
    density=(np.array(q)<180).mean()
    cw=520 if kind=="picture" else 450;canvas=Image.new("L",(cw,250),255)
    w,h=q.size; factor=min(canvas.width/w,canvas.height/h)
    q=q.resize((round(w*factor),round(h*factor)),Image.Resampling.LANCZOS)
    canvas.paste(q,((cw-q.width)//2,(250-q.height)//2))
    return canvas,round(density,8)
def sample(t):
    rec=index[t['folio']+'r'];path=R/rec['file']
    x,y=int(t['tx']),int(t['ty'])
    p=tuple(int(t[k]) for k in ('pl','pt','pr','pb'))
    with Image.open(path) as im:
        im=im.convert('RGB')
        return [process(im.crop(box),kind) for box,kind in [((x,y,x+450,y+250),'text'),(p,'picture')]]
if __name__=='__main__':
    rows=[t for t in read('setup/boxes.csv') if t['tx']]
    for i in range(0,len(rows),14):
        out=Image.new('L',(2*760,7*195),255)
        for j,t in enumerate(rows[i:i+14]):
            x=760*(j%2);y=195*(j//2)
            for k,(im,dens) in enumerate(sample(t)):
                out.paste(im.resize((round(im.width*0.68),170)),(x+24+365*k,y))
            ImageDraw.Draw(out).text((x,y+40),t['folio'],fill=0)
        out.save('setup/test%d.jpg'%i,quality=91)

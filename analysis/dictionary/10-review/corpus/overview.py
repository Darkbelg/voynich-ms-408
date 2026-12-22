from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
import csv,hashlib
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
sources=list(csv.DictReader(open(HERE/'sources.csv')))
dst=HERE/'overview'
dst.mkdir(exist_ok=True)
def create(r):
    path=ROOT/r['file'];n=int(r['order'])
    with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
    with Image.open(path) as im:
        assert im.size==(int(r['width']),int(r['height']))
        im.thumbnail((2100,1840))
        im.convert('RGB').save(dst/f'{n:03}.jpg',quality=87)
    return n
def sheets():
    for k in range(1,214,16):
        out=Image.new('RGB',(1260,1580),'#f8f6ef')
        d=ImageDraw.Draw(out)
        for i in range(k,min(214,k+16)):
            x=(i-k)%4*315;y=(i-k)//4*395
            im=Image.open(dst/f'{i:03}.jpg')
            im.thumbnail((309,367))
            d.text((x+4,y+1),str(i)+'   '+sources[i-1]['yale_label'],fill='#143e35',font=ImageFont.load_default(size=15))
            out.paste(im,(x+(315-im.width)//2,y+22))
        out.save(dst/f'pages-{k:03}.jpg',quality=92)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        for i in pool.map(create,sources):
            if i%20==0:print(i,flush=True)
    sheets()

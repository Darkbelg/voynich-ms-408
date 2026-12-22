from pathlib import Path
import math,csv,hashlib
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:index={int(r['order']):r for r in csv.DictReader(f)}
def save(filename,cols,records):
    with (D/(filename+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(cols.split());out.writerows(records)
def crop(im,n,box,scale=1):
    x,y,r,b=box
    img=im.crop(box)
    if scale!=1:img=img.resize(((r-x)*scale,(b-y)*scale),Image.Resampling.BICUBIC)
    v=Image.new("RGB",(img.width+40,img.height+40),'white')
    v.paste(img,(40,40));d=ImageDraw.Draw(v)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for k in range(x,r):
        q=40+(k-x)*scale
        if k%10==0:d.line((q,29,q,39),fill='black')
        if k%(20 if scale>1 else 50)==0:d.text((q,25),str(k),anchor='mb',font=font,fill='black')
    for k in range(y,b):
        q=40+(k-y)*scale
        if k%10==0:d.line((32,q,39,q),fill='black')
        if k%20==0:d.text((31,q),str(k),anchor='rm',font=font,fill='black')
    v.save(D/(n+'.png'))
if __name__=='__main__':
    rec=index[175]
    path=R/rec['file']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==rec['sha256']
    im=Image.open(path)
    im.resize((1081,1506)).save(D/'page.jpg',quality=95)
    crop(im,'row',(400,850,2410,1630))
    crop(im,'central',(935,990,1520,1530),2)
    crop(im,'left',(510,1090,1080,1190),3)
    crop(im,'mid',(935,1080,1555,1215),3)
    crop(im,'right',(1690,1070,2200,1230),3)
    crop(im,'complete',(480,1010,2600,1510))
    crop(im,'below',(450,1650,2650,2180))
    crop(im,'large',(430,2400,2650,3160))
    crop(im,'far',(2150,1070,2470,1230),3)
    crop(im,'c',(963,1090,1103,1165),7)
    crop(im,'f',(1750,1110,1910,1220),7)
    crop(im,'ab',(636,1084,925,1175),5)
    crop(im,'g',(1950,1130,2120,1220),5)
    crop(im,'lower',(1120,1680,1750,1900),2)

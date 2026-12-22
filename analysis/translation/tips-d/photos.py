from pathlib import Path
import math,csv,hashlib
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:index={int(r['order']):r for r in csv.DictReader(f)}
windows=[(6,1292,660,1493,749),(43,1232,519,1389,579),(43,1091,1982,1248,2054),(49,576,749,799,829),(178,4011,2265,4415,2379)]
def save(filename,cols,records):
    with (D/(filename+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(cols.split());out.writerows(records)
if __name__=='__main__':
    data=[]
    for i,(scan,l,t,r,b) in enumerate(windows):
        name='ABCDE'[i]
        record=index[scan]
        path=R/record['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
        im=Image.open(path)
        w,h=im.size
        im.resize((w//4,h//4)).save(D/f'{scan}.jpg',quality=95)
        im.crop((0 if scan!=178 else 2450,t-190,w if scan!=178 else 5090,b+190)).save(D/(name+'-row.jpg'),quality=98,subsampling=0)
        x=l-70;y=t-45
        crop=im.crop((x,y,r+70,b+45))
        f=3 if scan==178 else 4
        crop=crop.resize((crop.width*f,crop.height*f),Image.Resampling.BICUBIC)
        v=Image.new("RGB",(crop.width,crop.height+37),'white')
        v.paste(crop,(0,37))
        d=ImageDraw.Draw(v)
        font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
        for k in range(x,r+70):
            if k%10==0:d.line(((k-x)*f,26,(k-x)*f,36),fill='black')
            if k%20==0:d.text(((k-x)*f,25),str(k),anchor='mb',font=font,fill='black')
            if k in (l,r):d.line(((k-x)*f,0,(k-x)*f,36),width=2,fill='red')
        v.save(D/(name+'.png'))
        data.append([name,scan,record['yale_label'],l,t,r,b,'../../../'+record['file'],record['yale_original_url'],record['sha256']])
    save('sources','window scan folio l t r b local yale sha256',data)
    src=Image.open(R/index[43]['file'])
    for i,box in [('B',(1296,535,1395,584)),('C',(1148,2003,1253,2059))]:
        detail=src.crop(box)
        detail.resize((detail.width*10,detail.height*10),Image.Resampling.NEAREST).save(D/(i+'-pixels.png'))

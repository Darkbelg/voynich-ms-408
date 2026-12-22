from pathlib import Path
import math,csv,hashlib
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:index={int(r['order']):r for r in csv.DictReader(f)}
windows={191:(1410,2130,2040,2250),192:(900,2030,1600,2160)}
def save(filename,cols,records):
    with (D/(filename+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(cols.split());out.writerows(records)
if __name__=='__main__':
    data=[]
    for scan,(l,t,r,b) in windows.items():
        name=str(scan)
        record=index[scan]
        path=R/record['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest()==record['sha256']
        im=Image.open(path)
        w,h=im.size
        im.resize((w//4,h//4)).save(D/f'{scan}.jpg',quality=95)
        im.crop((0,t-185,w,b+185)).save(D/(name+'-row.png'))
        for i,(start,end) in enumerate(((l-80,(l+r)//2+60),((l+r)//2-60,r+80))):
            crop=im.crop((start,t-45,end,b+45))
            f=3
            crop=crop.resize((crop.width*f,crop.height*f),Image.Resampling.BICUBIC)
            v=Image.new("RGB",(crop.width+35,crop.height+37),'white')
            v.paste(crop,(35,37))
            d=ImageDraw.Draw(v)
            font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
            for k in range(start,end):
                x=(k-start)*f+35
                if k%10==0:d.line((x,26,x,36),fill='black')
                if k%20==0:d.text((x,25),str(k),anchor='mb',font=font,fill='black')
                if k in (l,r):d.line((x,0,x,36),width=2,fill='red')
            for k in range(t-45,b+45):
                y=(k-t+45)*f+37
                if k%10==0:d.line((29,y,34,y),fill='black')
                if k%20==0:d.text((28,y),str(k),anchor='rm',font=font,fill='black')
            v.save(D/(name+'-'+str(i)+'.png'))
        data.append([name,record['yale_label'],l,t,r,b,'../../../'+record['file'],record['yale_original_url'],record['sha256']])
    save('sources','scan folio l t r b local yale sha256',data)
    details={191:[(1430,2160,1570,2240),(1560,2140,1760,2245),(1750,2130,1950,2240),(1940,2120,2130,2228)],192:[(906,2038,1142,2147),(1142,2050,1348,2140),(1336,2058,1525,2150),(1520,2065,1680,2150)]}
    for scan,boxes in details.items():
        im=Image.open(R/index[scan]['file'])
        for i,(l,t,r,b) in enumerate(boxes):
            im.crop((l,t,r,b)).resize(((r-l)*5,(b-t)*5),Image.Resampling.NEAREST).save(D/f'{scan}-detail{i}.png')

from pathlib import Path
import csv,hashlib
from PIL import Image,ImageDraw
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
targets=[(6,1292,660,1493,749),(43,1232,519,1389,579),(43,1091,1982,1248,2054),(49,576,749,799,829),(178,4011,2265,4415,2379)]
sources={int(row['order']):row for row in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if int(row['order']) in {6,43,49,178}}
if __name__=='__main__':
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=sources[6].keys())
        out.writeheader()
        out.writerows(sources.values())
    for n,r in sources.items():
        p=ROOT/r['file']
        assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
        im=Image.open(p)
        w,h=im.size
        overview=im.resize((w//5,h//5))
        d=ImageDraw.Draw(overview)
        for k,(scan,x,y,u,v) in zip('ABCDE',targets):
            if n!=scan: continue
            d.rectangle((x//5,y//5,u//5,v//5),outline='#a01030')
            d.text((x//5-10,y//5),k,fill='#a01030')
            l,r=(0,w) if n!=178 else (2400,w)
            a=im.crop((l,y-140,r,v+140))
            a.resize((a.width//2,a.height//2)).save(H/(k+'row.png'))
            a=im.crop((x-220,y-90,u+220,v+90))
            a.resize((a.width*2,a.height*2),Image.Resampling.NEAREST).save(H/(k+'near.png'))
            z=4 if n!=178 else 3
            f,g=x-55,y-25
            a=im.crop((f,g,u+55,v+25))
            b=Image.new('RGB',(a.width*z+78,a.height*z+48),'white')
            b.paste(a.resize((a.width*z,a.height*z),Image.Resampling.NEAREST),(40,24))
            q=ImageDraw.Draw(b)
            for i in range(f,u+55):
                if i%10:continue
                xx=40+(i-f)*z
                for yy in (0,b.height-23):
                    q.text((xx-12,yy),str(i),fill='black')
                    q.line((xx,yy+11,xx,yy+19),fill='black')
            for j in range(g,v+25):
                if j%10:continue
                yy=24+(j-g)*z
                for xx in (0,b.width-36):
                    q.text((xx,yy-5),str(j),fill='black')
            b.save(H/(k+'.png'))
        overview.save(H/(str(n)+'.jpg'),quality=92)

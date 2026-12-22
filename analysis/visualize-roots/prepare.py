"""Generate image tiles and neutral research sheets from the ordinary colour scans."""
import csv,os
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
def read(p):
    with open(p) as f:return list(csv.DictReader(f))
files={r['order']:r for r in read('../../index.csv')}
rows= [r for r in read('../plant-label-index/fragment.csv') if 175<=int(r['scan'])<=182]+read('../plant-label-index/herbal.csv')
parts={'a':(68,94),'b':(95,114),'c':(115,143),'d':(144,172),'e':(173,200),'f':(201,213),'g':(214,241)}
parts.update({chr(104+i):(1+22*i,22*(i+1) if i<5 else 134) for i in range(6)})
def box(r):return tuple(int(r[k]) for k in ('left','top','right','bottom'))
def prep():
    for d in ['tiles','sheets','overview']:Path(d).mkdir(exist_ok=True)
    for scan in sorted(set(r['scan'] for r in rows),key=int,reverse=True):
        with Image.open('../../'+files[scan]['file']) as im:
            for r in rows:
                if r['scan']!=scan:continue
                k=r['id']
                a=im.crop(box(r))
                a.thumbnail((1050,1390) if k.startswith('H') else (850,950),Image.Resampling.LANCZOS)
                a.save('tiles/'+k+'.jpg',quality=92,subsampling=0)
            if int(scan)>=175:
                im.thumbnail((3000,1640))
                im.save('overview/'+scan+'.jpg',quality=92)
    for part,(start,end) in parts.items():
        large=part>='h'
        ids=[f'H{i:03}' if large else str(i) for i in range(start,end+1) if i not in (217,228)]
        w,h=(387,513) if large else (357,374)
        each=6 if large else 9
        title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
        for t in range(0,len(ids),each):
            out=Image.new('RGB',(3*w,h*(each//3)),'#f5f5f5')
            draw=ImageDraw.Draw(out)
            for i,k in enumerate(ids[t:t+each]):
                a=Image.open('tiles/'+k+'.jpg')
                a.thumbnail((w-26,h-35))
                x=i%3*w+(w-a.width)//2
                y=i//3*h+25
                out.paste(a,(x,y));draw.text((x,y-24),k,font=title,fill='#151a47')
                for j in range(0,11):
                    left,top=x+round(j*a.width/10),y+round(j*a.height/10)
                    d=8 if j==5 else 4
                    draw.line((left,y-1,left,y-d),fill='#006363',width=2)
                    draw.line((x-1,top,x-d,top),fill='#006363',width=2)
            out.save(f'sheets/{part}{1+t//each}.jpg',quality=92)
if __name__=='__main__': prep()

from pathlib import Path
import csv,hashlib
from PIL import Image,ImageFont,ImageDraw
D=Path(__file__).resolve().parent
R=D.parents[2]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,cols,rows):
    with (D/(name+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(cols.split());out.writerows(rows)
def records(p):
    with p.open() as f: yield from csv.DictReader(f,delimiter='\t' if p.suffix=='.tsv' else ',')
def crop(img,name,l,t,r,b,scale=1):
    im=img.crop((l,t,r,b))
    if scale!=1:im=im.resize((int((r-l)*scale),int((b-t)*scale)),Image.Resampling.LANCZOS)
    out=Image.new("RGB",(im.width+44,im.height+30),"white")
    out.paste(im,(44,30));d=ImageDraw.Draw(out)
    step=50 if scale>=1 else 200
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for x in range(l-l%step,r,step):
        if x<l:continue
        pos=44+(x-l)*scale;d.text((pos,16),str(x),anchor='mb',fill='black',font=font);d.line((pos,18,pos,29),fill='black')
    for y in range(t-t%step,b,step):
        if y<t:continue
        pos=30+(y-t)*scale;d.text((33,pos),str(y),anchor='rm',fill='black',font=font);d.line((35,pos,43,pos),fill='black')
    out.save(D/(name+'.jpg'),quality=98,subsampling=0)
rec=next(r for r in records(R/'index.csv') if r['order']=='178')
if __name__=='__main__':
    img=Image.open(R/rec['file'])
    assert sha(R/rec['file'])==rec['sha256']
    crop(img,'panel',2800,0,img.width,img.height,.38)
    for lane,t,b in [('top',80,1060),('mid',665,1785),('bottom',2350,3640)]:
        for i,(l,r) in enumerate([(2920,4650),(4280,5900),(5630,7450)]):
            crop(img,lane+str(i+1),l,t,r,b)
    crop(img,'F157',4210,2600,5010,3210,2)
    crop(img,'F166',6360,1050,6890,1710,2)
    crop(img,'F156',3820,2520,4450,2980,2)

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
index={int(r['order']):r for r in records(R/'index.csv')}
target={163:(844,3227,1071,3338),178:(2755,1277,2868,1369),180:(2179,1001,2285,1059)}
def crop(im,title,l,t,r,b,s):
    v=im.crop((l,t,r,b))
    if s!=1:v=v.resize((int((r-l)*s),int((b-t)*s)),Image.Resampling.BICUBIC)
    out=Image.new("RGB",(v.width+48,v.height+32),'white')
    out.paste(v,(48,32));d=ImageDraw.Draw(out)
    step=10 if s>4 else (20 if s>1 else (50 if s==1 else 200))
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for i in range(l-l%step,r,step):
        if i<l:continue
        pos=48+(i-l)*s;d.text((pos,20),str(i),font=font,anchor='mb',fill='black');d.line((pos,20,pos,31),fill='black')
    for i in range(t-t%step,b,step):
        if i<t:continue
        pos=32+(i-t)*s;d.text((35,pos),str(i),font=font,anchor='rm',fill='black');d.line((37,pos,47,pos),fill='black')
    out.save(D/(title+'.png'))
if __name__=='__main__':
    context={163:(20,2220,2100,3790),178:(1470,180,3390,2360),180:(1220,120,2950,2480)}
    for sc,(l,t,r,b) in target.items():
        rec=index[sc];p=R/rec['file']
        assert sha(p)==rec['sha256']
        im=Image.open(p)
        crop(im,str(sc)+'-context',*context[sc],.6)
        crop(im,str(sc)+'-middle',l-380,t-300,r+380,b+320,1)
        crop(im,str(sc)+'-close',l-42,t-39,r+40,b+39,5 if sc==163 else 7)
    save('sources','scan folio box institution original local sha256',[[sc,index[sc]['yale_label'],' '.join(map(str,box)),'Yale University Library Beinecke MS 408',index[sc]['yale_original_url'],index[sc]['file'],index[sc]['sha256']] for sc,box in target.items()])

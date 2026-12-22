"""Transcribe the strip endpoints given by each reader. Do not realign."""
from pathlib import Path
import csv,re
from PIL import Image,ImageDraw
def nums(s):return list(map(int,re.findall('[0-9]+',s)))
data={}
for r in range(1,11):
    f=Path(f'readers/{r:02}/batch3.md')
    for line in f.read_text().splitlines():
        a=nums(line)
        if not a:continue
        if r==1 and line[:2].isdigit() and re.match(r'^.. A[23] ',line) and len(a)==8:s,_,_,x,X,y,Y,_=a
        elif r==2 and 'gap x0 x1' in line:s,_,_,_,_,_,x,X,_,y,Y=a
        elif r==3 and '  /  ' in line:s,_,_,_,_,x,X,y,Y=a
        elif r==4 and line.startswith('|') and len(a)==8:s,_,_,x,X,y,Y,_=a
        elif r==5 and line.startswith('- ') and len(a)==7:s,_,y,_,Y,x,X=a
        elif r==6 and ' | ' in line and len(a)==5:s,x,X,y,Y=a
        elif r==7 and ' | ' in line and len(a)==10:s,_,_,_,y,_,Y,x,X,_=a
        elif r==8 and line.startswith('|') and len(a)==7:s,_,x,X,y,Y,_=a
        elif r==9 and 'first span x' in line:s=a[0];x,X,y,Y=a[-4:]
        elif r==10 and len(a)==5 and line[0].isdigit():s,x,X,y,Y=a
        else:continue
        data[(s,r)]=(x,y,X,Y)
idx={int(d['order']):d for d in csv.DictReader(open('sources.csv'))}
out=Image.new('RGB',(1080,19*80),'white')
pen=ImageDraw.Draw(out)
gaps=[]
for i,d in enumerate(v for v in csv.DictReader(open('spans.tsv'),delimiter='\t') if v['gap_px'] or v['status'].startswith('gap rejected')):
    s,r=int(d['scan']),int(d['reader'])
    x,y,X,Y=data[s,r]
    assert X-x==int(d['gap_px'] or 50),(s,r,d['gap_px'],x,X)
    a,b=i%4*270,i//4*80
    with Image.open('../../../'+idx[s]['file']) as im:
        im=im.crop((x-47,y-10,X+47,Y+10))
        out.paste(im,(a+65,b+7))
    pen.text((a,b+22),f'{s}/{r}',fill='black',font_size=15)
    for u in (a+112,a+112+X-x):
        for v in (b+10,b+Y-y+18):pen.line((u,v,u,v+5),fill='red',width=2)
    gaps.append({k:d[k] for k in ('scan','reader','line','order','gap_px')} | dict(strip_x0=x,strip_y0=y,strip_x1=X,strip_y1=Y,raw_width=X-x,review='rejected: ink in strip' if not d['gap_px'] else 'threshold only' if r<3 else 'visual, approximate'))
out.save('details/gaps.png')
with open('gap-strips.csv','w') as f:
    w=csv.DictWriter(f,fieldnames=gaps[0].keys());w.writeheader();w.writerows(gaps)

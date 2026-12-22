from check import *
import re
from PIL import Image,ImageDraw
def values(line):return [int(s) for s in re.findall('[0-9]+',line)]
def strips(i):
    path=Path(f'readers/{i:02}/report.md')
    for l in path.read_text().splitlines():
        a=values(l)
        if i in (1,4,8,10) and re.match(r'^\|\d+A/',l) or i in (6,7) and re.match(r'^\d+A/',l) or i==3 and l.startswith('Following ') or i==5 and re.match(r'^- \d+A/\d+ order',l):
            n,_,o,x,X,y,Y,w=a[:8];yield n,o,x,X,y,Y,w
        elif i==2 and re.match(r'^\d+A ',l) and len(a)==8:
            n,_,o,x,X,y,Y,w=a;yield n,o,x,X,y,Y,w
        elif i==9 and 'threshold ' in l and '#' in l:
            n,_,o,x,X,y,Y,limit=a;limits[n]=limit;yield n,o,x,X,y,Y,X-x
def make():
    sheet=Image.new('RGB',(1080,19*84),'white');pen=ImageDraw.Draw(sheet)
    out=[]
    for i in range(1,11):
        r=f'{i:02}';a=targets(r)
        raw={int(d['scan']):d for d in rows(f'readers/{r}/A.tsv') if d['gap_px']}
        for n,o,x,X,y,Y,w in strips(i):
            d=raw[n];t=a[str(n)+'A']
            assert int(d['order'])==o and X-x==int(d['gap_px'])==w,(r,n,d,o,x,X,w)
            c,b,_,_=bounds(t,'crop_')
            j=len(out);u=j%4*270;v=j//4*84
            with Image.open(t['path']) as im:
                part=im.crop((x-c-50,y-b-12,X-c+50,Y-b+12));sheet.paste(part,(u+62,v+4))
            pen.text((u,v+12),f'{r}/{n}',fill='black',font_size=14)
            for k in (u+112,u+112+w):
                for h in (v+8,v+Y-y+18):pen.line((k,h,k,h+5),fill='red',width=2)
            review=flags.get((r,n),'strip only')
            if not (int(d['y0'])<=y<Y<=int(d['y1'])):review+=' / beyond span height'
            out.append(dict(reader=r,scan=n,line=d['line'],after=o,x0=x,y0=y,x1=X,y1=Y,raw_width=w,method=method[r]+(str(limits[n]) if i==9 else ""),review=review))
    sheet.save('detail/gaps.png')
    with open('gap-strips.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=out[0].keys());w.writeheader();w.writerows(out)
    print(len(out),[d for d in out if 'beyond' in d['review']])
limits={}
method={f'{i:02}':{1:'PIL L cutoff 150',2:'PIL L cutoff 125',8:'PIL L cutoff 135',9:'PIL L cutoff '}.get(i,'visual edge estimate') for i in range(1,11)}
flags={('03',75):'reject / strip above named span',('07',91):'damaged area',('08',91):'damaged area',('07',90):'drawing edge',('08',90):'drawing edge',('07',92):'between uprights',('08',92):'inside hook',('08',94):'after speck',('07',94):'ignores speck'}
if __name__=='__main__':make()

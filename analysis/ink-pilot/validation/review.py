import csv
from PIL import Image,ImageDraw
from pathlib import Path
Path('review').mkdir(exist_ok=True)
for r in csv.DictReader(open('windows.csv')):
    f='inputs/'+r['id']+'.png'
    im=Image.open(f)
    ox,oy,x,y=[int(r[k]) for k in ('cx','cy','x0','y0')]
    for j in range(2):
        X=x-25+j*550
        Y=y-50
        tile=im.crop((X-ox,Y-oy,X-ox+650,Y-oy+350))
        res=Image.new('RGB',(1300,752),'white')
        res.paste(tile.resize((1300,700)),(0,26))
        d=ImageDraw.Draw(res)
        for k in range(X,X+650):
            if k%10:continue
            u=(k-X)*2
            for v,s in [(26,-1),(726,1)]:
                d.line((u,v,u,v+s*(10 if k%50==0 else 4)),fill='black')
                if k%50==0:d.text((u,v+s*17),str(k),fill='black',anchor='mm')
        for k in range(Y,Y+350):
            if k%50==0:d.text((2,(k-Y)*2+26),str(k),fill='black',anchor='lm')
        res.save('review/'+r['id']+str(j)+'.jpg',quality=96)

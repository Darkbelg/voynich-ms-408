from PIL import Image,ImageDraw
from pathlib import Path
import random,csv
D=Path(__file__).resolve().parent
scans=list(csv.DictReader(open(D/'../../../../index.csv')))
panels=[]
for path in ('la','lb','lc'):
    for r in csv.DictReader(open(D/(path+'.tsv')),delimiter='\t'):
        n,line,x,y,v=map(int,[r[k] for k in ('scan','row','x','y','v')])
        if not line: continue
        with Image.open(D/'../../../..'/scans[n-1]['file']) as im:
            for loc,a,b in [('edge',x,y),('inside',x+240,v)]:
                panels.append(([n,line,loc,a,b],im.crop((a-29,b-119,a+134,b+51)).convert('RGB')))
random.Random(408117).shuffle(panels)
with open(D/'key.csv','w') as f:
    out=csv.writer(f)
    out.writerow(['id','scan','row','window','x','y'])
    for start in range(0,len(panels),24):
        sheet=Image.new('RGB',(6*180,4*202),'#eeeae1')
        draw=ImageDraw.Draw(sheet)
        for i,(r,im) in enumerate(panels[start:start+24]):
            no=start+i+1
            out.writerow([no,*r])
            x,y=i%6*180+7,i//6*202+20
            sheet.paste(im,(x,y))
            draw.text((x+74,y-16),str(no),fill='black')
            for dx in [29,134]:
                draw.line((x+dx,y+171,x+dx,y+179),fill='red',width=2)
            for dx in [-6,164]:
                draw.line((x+dx,y+119,x+dx+5,y+119),fill='blue',width=2)
        sheet.save(D/f'panel{1+start//24}.png')

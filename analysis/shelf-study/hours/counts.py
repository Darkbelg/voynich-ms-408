from pathlib import Path
from PIL import Image,ImageDraw
from collections import Counter
import csv
D=Path(__file__).resolve().parent
counts=Counter()
out={}
data=[]
for i,row in enumerate((D/'heads.txt').read_text().splitlines(),1):
    s,sign,*xy=row.split()
    if s not in out:
        im=Image.open(next((D.parents[2]/'images').glob(s+'_*.tif')))
        im.thumbnail((3300,1140) if int(s)<132 else (900,1060))
        out[s]=im
    im=out[s]
    with Image.open(next((D.parents[2]/'images').glob(s+'_*.tif'))) as f:w,h=f.size
    draw=ImageDraw.Draw(im)
    for p in xy:
        x,y=map(int,p.split(','))
        counts[sign]+=1
        data.append([sign,s,i,counts[sign],round(x*w/im.width),round(y*h/im.height)])
        unclear=sign=='Leo' and counts[sign]==16
        data[-1].append(int(unclear))
        draw.text((x-5,y-6),str(counts[sign])+('?' if unclear else ''),fill='white',stroke_width=2,stroke_fill=['blue','red','green'][i%3])
for s,im in out.items():im.save(D/('count'+s+'.jpg'),quality=92)
print(counts)
with (D/'people.tsv').open('w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n');writer.writerow(['sign','scan','band_id','index','x_approx','y_approx','possible_only']);writer.writerows(data)
for leo in (29,30):
    v=[n if s!='Leo' else leo for s,n in list(counts.items())[:7]]
    for hypothesis in ([30]*7,[28,31,30,31,30,31,31],[24]*7):
        print(v,hypothesis,sum(x==y for x,y in zip(v,hypothesis)),sum(abs(x-y) for x,y in zip(v,hypothesis)))

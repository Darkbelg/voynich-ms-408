import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from PIL import Image,ImageDraw
I=D/'inspection'
m=json.load(open(D/'maps.json'))
prior={r['link'].split('#')[1]:r for r in read(I/'before.csv',',')}
rows=[];jobs=defaultdict(list)
for r in read(I/'proposals.csv',','):
 n=int(r['scan'])
 if any(k<=n<=k+5 for k in (37,83,127,145,178,195)):continue
 k=len(rows)+1
 s=prior[r['selection'].split('#')[1]]
 a=next(t for t in m[str(n)] if t['id']==r['box'])
 z=next((z for z in pages[n-1]['regions']if z['id']==a.get('zone')),None)
 angle=round((-(z['turn']or 0)if z else a.get('turn',0))/90)*90%360
 rows.append(dict(id=k,**r,turn=angle,reference=s['scan'],bbox=' '.join(map(str,a['b'])),old=' '.join(map(str,rect(s)))))
 jobs[n].append((k,0,a['b'],angle))
 jobs[int(s['scan'])].append((k,1,rect(s),int(s['clockwise'])))
sheets={}
for n,tasks in jobs.items():
 with Image.open(D/pages[n-1]['file'])as im:
  for k,side,b,angle in tasks:
   panel=(k-1)//8
   if panel not in sheets:sheets[panel]=Image.new('RGB',(1220,8*224),'#fcf9ef')
   out=sheets[panel];d=ImageDraw.Draw(out)
   x,y,u,v=b;cx,cy=(x+u)//2,(y+v)//2
   w,h=(108,290)if angle%180 else (290,108)
   tile=im.crop((cx-w,cy-h,cx+w,cy+h)).rotate(-angle,expand=True)
   l,t=38+side*590,4+224*((k-1)%8)
   out.paste(tile,(l,t));d.text((3,t+98),str(k),fill='black')
   dx,dy=((v-y)//2,(u-x)//2)if angle%180 else ((u-x)//2,(v-y)//2)
   for a in [-1,1]:
    for c in [-1,1]:
     px,py=l+290+a*(dx+3),t+108+c*(dy+3)
     d.line([(px-a*9,py),(px,py),(px,py-c*9)],fill='#c32522',width=2)
for i,sheet in sheets.items():sheet.save(I/f'page{i+1}.jpg',quality=97,subsampling=0)
with open(I/'key.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

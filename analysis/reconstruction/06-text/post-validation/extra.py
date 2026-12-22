from probes import *
from pathlib import Path
targets={187:[(7,900,946),(9,735,1097),(12,850,1336),(18,920,1730),(30,910,2603),(32,865,2730),(35,866,2953),(36,1110,3005),('high',1595,1148),('low',1660,1221)],188:[(5,1020,513)],189:[(8,840,716),(12,640,969),(20,851,1487),(22,868,1623),(32,915,2280),(33,906,2342),(39,930,2766),(45,904,3124)],190:[(39,626,2763)]}
im=Image.new('RGB',(1410,1400),'white')
d=ImageDraw.Draw(im)
j=0;measure=[]
selected=Path('extra-selection.txt')
choice=selected.read_text().split() if selected.exists() else None
for s,probes in targets.items():
 pic=Image.open(src[s]['local']);a=np.asarray(pic.convert('L'))
 for n,x,y in probes:
  u=705*(j//10)+86;v=140*(j%10)
  im.paste(pic.crop((x,y-62,x+605,y+68)),(u,v+4))
  d.text((u-81,v+15),f'{s}/{n}\n{y}\nx{x}',font_size=14,fill='black')
  for p in (v+57,v+76):d.line((u-15,p,u-1,p),fill='red')
  gs=[(i,k) for i,k in openings(a,y,x,151) if i>x+35 and k-i>=12]
  for l,(i,k) in enumerate(gs,1):
   d.text((u+(i+k)//2-x,v+8),str(l),fill='blue',anchor='mt',font_size=14)
   for dx in (i,k-1):d.point((u+dx-x,v+57),fill='blue')
  if choice:
   c=choice[j];out=[s,n,x,y-9,y+10,c]
   if c!='-':
    i,k=gs[int(c)-1];z=(i+k-1)//2
    out.extend([i,k,z])
    for th in [135,151,167]:
     out.append(next((m-l for l,m in openings(a,y,x,th) if l<=z<m),''))
   measure.append(out+['']*(12-len(out)))
  j+=1
if choice:
 assert len(choice)==j
 write('extra-gaps.csv','scan row probe_x y0 y1 chosen x0 x1 test_x width135 width151 width167',measure)
else:im.save('extra.jpg',quality=97)
